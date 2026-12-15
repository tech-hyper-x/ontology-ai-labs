// 검색 순위 없이 한 편의 저장 위치를 확인
MATCH (p:Paper {pmid:'34526717'})
RETURN p.pmid AS pmid, p.chunk_id AS chunk_id, p.source AS source,
       p.has_abstract AS has_abstract, p.title AS title;
