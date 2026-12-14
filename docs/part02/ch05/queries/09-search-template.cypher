// 1. Neo4j Browser에서 6행의 :params 한 줄만 실행합니다. 항목 이름에는 따옴표를 붙이지 않습니다.
// 2. 같은 탭에서 16~56행 전체를 실행합니다. 첫 행의 doc_id와 결과 건수를 확인합니다.
// 3. 6행에서 k: 5를 k: 3으로만 바꿔 실행한 뒤 16~56행을 다시 실행합니다.
// 두 검색은 각각 최대 20건의 후보를 찾습니다. k는 순위를 합친 뒤 화면에 보여 줄 최대 건수입니다.
// 질문은 'CQ-11'로 유지합니다. q와 qvec이 null이면 저장된 검색어와 질문 벡터를 사용합니다.
:params {example: 'CQ-11', q: null, qvec: null, mode: 'hybrid', k: 5, source: null}

// CQ-15 증상 · 키워드 S로 찾은 근거 문서와 연결 부품은? (하이브리드 검색: BM25 + 벡터 → RRF → 그래프)
// 1) BM25 키워드 검색 (doc_fulltext 전문 색인, Lucene BM25 점수) 상위 20건
// 2) 벡터 검색 (doc_vector 색인, 코사인 유사도) 상위 20건
// 3) RRF 결합: 문서마다 Σ 1 / (60 + 순위). 한쪽에만 나온 문서도 점수를 받는다
// 4) 상위 k건 문서 → DESCRIBED_IN → 부품(고장 모드 경유 포함) → 최신 판에서 쓰이는 어셈블리
// 파라미터: q(Lucene 검색어) · qvec(질문 임베딩) · mode(hybrid · bm25 · vector) · k · source · example
// 추가 비교에서는 한 번에 한 조건만 바꿉니다. 검색 방식은 mode에 'bm25', 'vector', 'hybrid' 중 하나를 넣습니다.
// 검색 범위는 source에 null(부품표 제외), 'readme', 'issue' 중 하나를 넣고 결과와 함께 기록합니다.
OPTIONAL MATCH (ex:SearchExample {id: $example})
WITH coalesce($q, ex.lucene) AS q, coalesce($qvec, ex.embedding) AS v, coalesce($mode, 'hybrid') AS mode
CALL (q, v, mode) {
  WITH q WHERE mode IN ['hybrid', 'bm25'] AND q IS NOT NULL  // 이 검색을 쓰지 않으면 건너뛴다
  CALL db.index.fulltext.queryNodes('doc_fulltext', q, {limit: 20}) YIELD node, score
  WHERE ($source = 'all' OR ($source IS NULL AND node.source <> 'bom_text') OR node.source = $source)
  WITH collect({doc: node, score: score}) AS hits
  UNWIND range(0, size(hits) - 1) AS i
  RETURN hits[i].doc AS doc, 'bm25' AS method, i + 1 AS rank, hits[i].score AS score
  UNION ALL
  WITH v WHERE mode IN ['hybrid', 'vector'] AND v IS NOT NULL
  CALL db.index.vector.queryNodes('doc_vector', 20, v) YIELD node, score
  WHERE ($source = 'all' OR ($source IS NULL AND node.source <> 'bom_text') OR node.source = $source)
  WITH collect({doc: node, score: score}) AS hits
  UNWIND range(0, size(hits) - 1) AS i
  RETURN hits[i].doc AS doc, 'vector' AS method, i + 1 AS rank, hits[i].score AS score
}
WITH doc, collect({method: method, rank: rank, score: score}) AS hits
WITH doc, hits,
     reduce(s = 0.0, h IN hits | s + 1.0 / (60 + h.rank)) AS rrf,
     reduce(b = 999, h IN hits | CASE WHEN h.rank < b THEN h.rank ELSE b END) AS best
ORDER BY rrf DESC, best, doc.doc_id
LIMIT $k
OPTIONAL MATCH (x)-[l:DESCRIBED_IN]->(doc) WHERE x:Part OR x:FailureMode
OPTIONAL MATCH (fp:Part)-[:HAS_FAILURE_MODE]->(x)
WITH doc, hits, rrf, best, coalesce(fp, x) AS part, l, x
OPTIONAL MATCH (rev:Revision {is_latest: true})
OPTIONAL MATCH (a:Assembly)-[:HAS_BOM_LINE]->(:BOMLine {revision_id: rev.revision_id})-[:REFERS_TO]->(part)
WITH doc, hits, rrf, best, part, l, x, collect(DISTINCT a.name) AS assemblies
WITH doc, hits, rrf, best,
     collect(DISTINCT CASE WHEN part IS NULL THEN null ELSE
       {part_id: part.part_id, sku: part.sku, name: part.name, method: l.method, confidence: l.confidence,
        via: CASE WHEN x:FailureMode THEN x.fm_id ELSE 'direct' END, assemblies: assemblies} END) AS parts
RETURN doc.doc_id AS doc_id, doc.path AS path, doc.title AS title, doc.line AS line, doc.source AS source,
       doc.text AS text, round(rrf, 4) AS score,
       [h IN hits WHERE h.method = 'bm25' | h.rank][0] AS bm25_rank,
       [h IN hits WHERE h.method = 'vector' | h.rank][0] AS vector_rank,
       [h IN hits WHERE h.method = 'bm25' | round(h.score, 3)][0] AS bm25_score,
       [h IN hits WHERE h.method = 'vector' | round(h.score, 3)][0] AS vector_score,
       parts
ORDER BY rrf DESC, best, doc_id
