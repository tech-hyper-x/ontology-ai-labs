# Part 3 Ch3 · 관계 설계와 근거 검토

[장표 번호별 실습 안내](../../../docs/part03/ch03/README.md#장표-번호별-실습) · [전체 조회 파일](../../../docs/part03/ch03/slide-212.md)

[바이오 실행 전 확인](../README.md) 후, 준비된 바이오 DB에서 읽기 전용으로 조회합니다. Browser에서 `:params` 줄을 먼저 실행하고 조회 본문은 별도로 실행합니다. 키 이름에는 따옴표를 붙이지 않습니다. 여러 본문이 있는 경우 세미콜론 하나까지를 한 번에 실행합니다.

- 247장 [관계 시작본](relation-start.csv) → 248~250장 01~04번 조회
- 253~255장 05~06번 조회 → 256장 [해석 시작본](interpretation-start.csv)
- 257~259장 07~09번 조회 → [검색 시작본](search-start.csv) → [기록 예시](search_observation-completed.csv)
- 260장 04번 파일의 첫 조회로 CLM-006 대조

수업용 고정 DB에서 2026-12-15에 9개 파일의 12개 조회와 입력 명령 6개를 확인했습니다. 검색 결과의 앞쪽 열에는 pmid, bm25_rank, vector_rank, evidence_targets를 배치했습니다. evidence_targets는 문서에 연결된 근거를 따라 확인한 표적이며 본문에서 언급한 모든 표적과는 구분됩니다. 저장 질문을 사용하며 외부 임베딩 호출은 없습니다.
