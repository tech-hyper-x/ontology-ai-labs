# 215~216장 · 같은 질문을 검색하고 논문 한 편 대조하기

[Ch1 전체 순서](README.md) · [원본 04_search_modes.cypher](../../../examples/part03/ch01/04_search_modes.cypher) · [Neo4j Browser](http://localhost:7475)

바이오 실습 DB에서 코드 상자 하나씩 순서대로 실행합니다. 각 조회는 읽기 전용입니다.

## 215장 · 두 색인을 확인합니다

chunk_fulltext와 chunk_vector가 모두 ONLINE인지 확인합니다.

```cypher
SHOW INDEXES YIELD name,state WHERE name IN ['chunk_fulltext','chunk_vector'] RETURN name,state;
```

## 저장한 모델과 차원을 확인합니다

강의 예시는 voyage:voyage-4, 1024차원입니다. hash:local에서는 같은 의미 검색 결과를 기대할 수 없습니다.

```cypher
MATCH (m:LabMeta {project:'bio-target-agent'}) RETURN m.embedding_provider AS provider,m.embedding_dim AS dimension;
```

## 키워드 검색 조건을 등록합니다

질문 Q-G12C와 다섯 건이라는 조건은 세 번 모두 같습니다.

```cypher
:params {example: "Q-G12C", q: null, qvec: null, mode: "bm25", k: 5, target: null, source: null}
```

## 검색 본문 전체를 실행합니다

키워드 첫 행의 pmid를 확인합니다. 아래 두 조건도 한 번에 하나씩 등록한 뒤 매번 이 본문 전체를 다시 실행합니다.

```cypher
OPTIONAL MATCH (ex:SearchExample {id: $example})
WITH coalesce($q, ex.lucene) AS q, coalesce($qvec, ex.embedding) AS v, coalesce($mode, 'hybrid') AS mode
CALL (q, v, mode) {
  WITH q WHERE mode IN ['hybrid', 'bm25'] AND q IS NOT NULL  // 이 검색을 쓰지 않으면 건너뛴다
  CALL db.index.fulltext.queryNodes('chunk_fulltext', q, {limit: 20}) YIELD node, score
  WHERE ($source IS NULL OR node.source = $source)
  WITH collect({doc: node, score: score}) AS hits
  UNWIND range(0, size(hits) - 1) AS i
  RETURN hits[i].doc AS doc, 'bm25' AS method, i + 1 AS rank, hits[i].score AS score
  UNION ALL
  WITH v WHERE mode IN ['hybrid', 'vector'] AND v IS NOT NULL
  CALL db.index.vector.queryNodes('chunk_vector', 20, v) YIELD node, score
  WHERE ($source IS NULL OR node.source = $source)
  WITH collect({doc: node, score: score}) AS hits
  UNWIND range(0, size(hits) - 1) AS i
  RETURN hits[i].doc AS doc, 'vector' AS method, i + 1 AS rank, hits[i].score AS score
}
WITH doc, collect({method: method, rank: rank, score: score}) AS hits
WITH doc, hits,
     reduce(s = 0.0, h IN hits | s + 1.0 / (60 + h.rank)) AS rrf,
     reduce(b = 999, h IN hits | CASE WHEN h.rank < b THEN h.rank ELSE b END) AS best
WHERE $target IS NULL OR $target IN coalesce(doc.targets, [])
ORDER BY rrf DESC, best, doc.chunk_id
LIMIT $k
OPTIONAL MATCH (e:Evidence)-[:FROM_SOURCE]->(doc)
OPTIONAL MATCH (tt:Target)-[:HAS_ASSOCIATION]->(:Association)-[:SUPPORTED_BY]->(e)
WITH doc, hits, rrf, best, collect(DISTINCT {evidence_id: e.evidence_id, target: tt.symbol}) AS ev
OPTIONAL MATCH (doc)-[mn:MENTIONS]->(x)
WITH doc, hits, rrf, best, ev,
     collect(DISTINCT CASE WHEN x IS NULL THEN null ELSE {kind: labels(x)[0], name: coalesce(x.symbol, x.label, x.name, x.mondo_id), confidence: mn.confidence} END) AS mentions
RETURN doc.chunk_id AS chunk_id, doc.pmid AS pmid, doc.title AS title, doc.year AS year, doc.source AS source,
       doc.text AS text, round(rrf, 4) AS score,
       [h IN hits WHERE h.method = 'bm25' | h.rank][0] AS bm25_rank,
       [h IN hits WHERE h.method = 'vector' | h.rank][0] AS vector_rank,
       [h IN hits WHERE h.method = 'bm25' | round(h.score, 3)][0] AS bm25_score,
       [h IN hits WHERE h.method = 'vector' | round(h.score, 3)][0] AS vector_score,
       [x IN ev WHERE x.evidence_id IS NOT NULL] AS evidence,
       [m IN mentions WHERE m IS NOT NULL] AS mentions
ORDER BY rrf DESC, best, chunk_id;
```

### 벡터 조건을 등록한 뒤 위 검색 본문을 다시 실행합니다

```cypher
:params {example: "Q-G12C", q: null, qvec: null, mode: "vector", k: 5, target: null, source: null}
```

### 결합 조건을 등록한 뒤 위 검색 본문을 다시 실행합니다

```cypher
:params {example: "Q-G12C", q: null, qvec: null, mode: "hybrid", k: 5, target: null, source: null}
```

|방식|첫 행 PMID|34759319의 순위|
|---|---|---|
|키워드|34471232|4위|
|벡터|39914665|2위|
|결합|34759319|1위|

위 순위는 강의용 색인에서 확인한 예시입니다. 다른 환경에서는 실제 순위를 기록합니다.

## 216장 · 결합 검색 1위 논문의 두 연결을 확인합니다

언급된 유전자 목록과 이 논문을 출처로 연결한 근거 수를 따로 읽습니다. 앞의 검색 조건과 독립적으로 실행할 수 있습니다.

```cypher
MATCH (p:Paper {pmid:'34759319'})
OPTIONAL MATCH (p)-[:MENTIONS]->(g:Gene)
WITH p,collect(DISTINCT g.symbol) AS mentions
OPTIONAL MATCH (e:Evidence)-[:FROM_SOURCE]->(p)
RETURN p.pmid AS pmid,p.title AS title,p.abstract AS abstract,mentions,count(DISTINCT e) AS linked_evidence;
```

## 결과 대조

PMID 34759319의 mentions에는 EGFR, KRAS, BRAF, FGFR2 네 이름이 있으며 순서는 달라질 수 있습니다. linked_evidence는 0입니다. 현재 그래프에서 이 논문을 출처로 연결한 근거 기록을 찾지 못했다는 뜻입니다. 논문 내용은 원문에서 확인합니다.
