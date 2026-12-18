# 286장 · 두 색인의 입력 확인

hybrid.py의 66행은 기존 사내 문서를 지우고 83행은 벡터 색인을 삭제합니다. 촬영에서는 코드를 읽고 아래 상태 조회만 실행합니다.


| 파일 및 위치 | 확인할 항목 |
|---|---|
| `scripts/build_index.py` 17~18행 | 연결을 열고 `index_chunks` 호출 |
| `src/bio_target_agent/retrieval/hybrid.py` 56~64행 | 초록이 있는 Paper에 Chunk 라벨 추가. 제목과 초록으로 한 청크를 만들고 번호에 `PMID:`를 붙임 |
| 67~81행 | 사내 문서 추가, 문서 벡터를 청크 번호로 연결 |
| 83~96행 | 벡터는 embedding, 전문 검색은 title과 text를 사용. 실제 제공자와 대체 사용 여부는 실행 요약에서 확인 |

[상태 조회문](../../../examples/part03/ch05/03_index_state.cypher)을 [Neo4j](http://localhost:7475/)에서 실행합니다. 이름이 일치하는 색인의 종류와 상태를 읽습니다.

### ① · 색인 상태

```cypher
SHOW INDEXES YIELD name, type, state
WHERE name IN ['chunk_fulltext', 'chunk_vector']
RETURN name, type, state ORDER BY name;
```

`chunk_fulltext`는 FULLTEXT, `chunk_vector`는 VECTOR입니다. 촬영 데이터에서는 둘 다 ONLINE입니다. ONLINE은 검색 준비 상태이며 개별 문장의 연결 품질은 [다섯 예문](context.md)으로 따로 확인합니다.
