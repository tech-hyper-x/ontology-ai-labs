# 289~293장 · 질문과 순위 비교

### 291장 · 논문 번호가 있는 경우

[번호 조회문](../../../examples/part03/ch05/04_paper_by_id.cypher)을 [Neo4j](http://localhost:7475/)에서 실행합니다. pmid는 34526717, chunk_id는 PMID:34526717입니다. source는 paper이고 초록이 있습니다.

### ① · 번호 조회

```cypher
MATCH (p:Paper {pmid:'34526717'})
RETURN p.pmid AS pmid, p.chunk_id AS chunk_id, p.source AS source,
       p.has_abstract AS has_abstract, p.title AS title;
```

### 292장 · 번호를 모를 때

저장 질문 Q-RESIST는 EGFR 억제제 내성 기전을 다룬 문헌을 찾습니다. [Ch3 검색 관찰표](../../../examples/part03/ch03/search_observation-completed.csv)와 비교합니다.

| 방식 | 첫 논문 PMID | 실행 파일 |
|---|---|---|
| 키워드 | 37060646 | [07](../../../examples/part03/ch03/07_search_bm25.cypher) |
| 벡터 | 39747003 | [08](../../../examples/part03/ch03/08_search_vector.cypher) |
| 순위 결합 | 40505315 | [09](../../../examples/part03/ch03/09_search_hybrid.cypher) |

각 파일의 `:params`를 한 번 실행하고 같은 창에서 그 아래 본문 전체를 따로 실행합니다. 결합 조회에서는 저장한 검색어와 벡터를 사용합니다. 9·16행에서 각 색인에 최대 20건을 요청하고 paper만 남긴 뒤 순위를 계산합니다. 22~28행에서 문서별 순위를 합치고 표적을 확인한 뒤 세 건으로 줄입니다.

### ① · 검색 조건

```cypher
:params {example: "Q-RESIST", q: null, qvec: null, mode: "hybrid", k: 3, target: "EGFR", source: "paper"}
```

### ② · 결합 검색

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
RETURN doc.pmid AS pmid,
       [h IN hits WHERE h.method = 'bm25' | h.rank][0] AS bm25_rank,
       [h IN hits WHERE h.method = 'vector' | h.rank][0] AS vector_rank,
       reduce(ts = [], x IN ev | CASE WHEN x.target IS NULL OR x.target IN ts THEN ts ELSE ts + [x.target] END) AS evidence_targets,
       round(rrf, 4) AS score, doc.chunk_id AS chunk_id,
       [x IN ev WHERE x.evidence_id IS NOT NULL] AS evidence,
       [m IN mentions WHERE m IS NOT NULL] AS mentions,
       [h IN hits WHERE h.method = 'bm25' | round(h.score, 3)][0] AS bm25_score,
       [h IN hits WHERE h.method = 'vector' | round(h.score, 3)][0] AS vector_score,
       doc.title AS title, doc.year AS year, doc.source AS source, doc.text AS text
ORDER BY rrf DESC, best, chunk_id;
```

결과표가 길면 첫 행의 pmid와 두 순위를 확인한 뒤 evidence_targets 오른쪽의 score를 읽습니다. 두 번째 행으로 내려가 3위와 8위를 대조합니다.

### 293장 · 4위 문서가 첫 줄에 오는 이유

| PMID | 키워드 | 벡터 | 결합 점수 | 결합 순위 |
|---|---:|---:|---:|---:|
| 40505315 | 4 | 4 | 0.0313 | 1 |
| 41152910 | 3 | 8 | 0.0306 | 2 |
| 37924972 | 2 | 10 | 0.0304 | 3 |

[24행의 계산](../../../examples/part03/ch03/09_search_hybrid.cypher#L22-L28)은 각 목록에서 얻은 1 / (60 + 순위)를 더합니다. 첫 논문은 1/64 + 1/64 = 0.03125입니다. 정렬은 반올림 전 값으로 하고 화면에는 소수점 아래 네 자리까지 보여 줍니다. 이 결과로 읽을 순서를 정한 뒤 [근거 카드](card.md)를 씁니다.
