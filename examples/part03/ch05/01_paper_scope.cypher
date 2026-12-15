// 논문 레코드 중 초록을 보유한 건과 실제 검색 대상 수
MATCH (p:Paper)
RETURN count(p) AS papers,
       count(CASE WHEN p.has_abstract THEN 1 END) AS with_abstract,
       count(CASE WHEN p:Chunk THEN 1 END) AS paper_chunks;
