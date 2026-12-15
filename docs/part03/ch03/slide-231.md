# 259장 · 두 검색에서 4위였던 논문이 결합 1위인 이유

[Ch3 실습 순서](README.md)

[바이오 Browser](http://localhost:7475/)에서 아래 상자를 한 번에 하나씩 실행합니다.

### [09_search_hybrid.cypher](../../../examples/part03/ch03/09_search_hybrid.cypher)

**1. 같은 질문의 결합 모드 지정**

mode hybrid를 지정하고 나머지 입력은 유지합니다.

```cypher
:params {example: "Q-RESIST", q: null, qvec: null, mode: "hybrid", k: 3, target: "EGFR", source: "paper"}
```

**2. 각 방식 후보의 순위를 합친 뒤 세 행 표시**

후보를 방식별로 최대 20건씩 요청하고 출처를 거른 후 순위를 합칩니다. 표적 필터를 적용하고 상위 3건을 표시합니다. 첫 행은 pmid 40505315, 양쪽 순위 4, evidence_targets EGFR입니다. [검색 관찰표](search.md)에 결과를 남깁니다.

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
