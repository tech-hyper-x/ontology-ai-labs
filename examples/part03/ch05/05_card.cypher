// 결합 검색에서 고른 PMID가 가리키는 논문
MATCH (p:Paper {pmid:'40505315'})
RETURN p.pmid AS pmid, p.title AS title, p.has_abstract AS has_abstract,
       left(p.abstract, 260) AS opening;
