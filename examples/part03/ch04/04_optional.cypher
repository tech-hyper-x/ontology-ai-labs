// start.json의 세 근거를 임시 행으로 구성합니다. 실제 그래프에는 쓰지 않습니다.
UNWIND [
  {id:'ev_demo_1', link:'cancer_gene_census@26.09'},
  {id:'ev_demo_2', link:null},
  {id:'ev_demo_3', link:'cancer_gene_census@26.09'}
] AS row
OPTIONAL MATCH (s:Source {source_id:row.link})
RETURN row.id AS evidence, s.source_id AS source
ORDER BY evidence;
