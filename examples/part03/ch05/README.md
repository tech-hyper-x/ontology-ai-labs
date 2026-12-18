# Ch5 · 실습 파일

[장표 순서와 실행 방법](../../../docs/part03/ch05/README.md)을 보면서 바이오 전용 Neo4j Browser에서 조회 파일 하나씩 실행합니다.

| 장표 | 파일 | 대조할 내용 |
|---|---|---|
| 284~285 | [01](01_paper_scope.cypher) · [02](02_chunk_sources.cypher) | 논문, 초록, 출처별 청크 수 |
| 286 | [03](03_index_state.cypher) | 두 검색 색인의 상태 |
| 287~288 | [예문](context-start.yaml) · [교정본](context-completed.yaml) | S4의 연결만 제거 |
| 291 | [04](04_paper_by_id.cypher) | 한 편의 PMID와 청크 번호 |
| 292~293 | [관찰표](../ch03/search_observation-completed.csv) · [결합 조회](../ch03/09_search_hybrid.cypher) | 첫 줄의 두 순위 |
| 294 | [05](05_card.cypher) · [빈 카드](card-start.csv) · [작성 예시](card-completed.csv) | 제목에서 읽은 표현과 판단 범위 |
| 295 | [06](06_review.cypher) · [검토 시작표](review-start.csv) · [작성 예시](review-completed.csv) | 별도 주장에 연결한 문헌과 인용 구절 |

작업본은 강의용 프로젝트의 data/exercises 폴더에 저장합니다. 로컬 시작 파일과 작업 파일 이름은 [문맥 실습](../../../docs/part03/ch05/context.md)과 [검토 실습](../../../docs/part03/ch05/review.md)에 적혀 있습니다.
