// 두 색인의 준비 상태만 조회
SHOW INDEXES YIELD name, type, state
WHERE name IN ['chunk_fulltext', 'chunk_vector']
RETURN name, type, state ORDER BY name;
