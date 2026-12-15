// 집계 단위는 검색 청크
MATCH (c:Chunk)
RETURN c.source AS source, count(c) AS chunks,
       count(c.embedding) AS with_vector
ORDER BY source;
