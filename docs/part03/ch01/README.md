# Part 3 Ch1 · 표적 비교 질문과 데이터 이해

[제조 실습에서 기록한 휠](../../part02/ch04/worksheets/query-record-completed.csv)은 개정판과 수량을 알면 검산할 수 있었습니다. 이번에는 비교표의 한 행에서 출발해 어느 버전의 자료와 어떤 근거를 사용했는지 확인합니다.

## 실습 전 준비

- 공개 저장소에는 작성표와 조회문이 있습니다. [실행 환경 안내](../../../examples/part03/README.md)를 확인하고 원본 파일과 앱은 강의에서 제공한 `bio-target-agent` 프로젝트를 사용합니다. 기존 바이오 DB와 색인이 준비돼 있으면 다시 적재할 필요가 없습니다.
- [바이오 Neo4j Browser](http://localhost:7475)에서 `bolt://localhost:7688`에 연결합니다. 각 코드 상자는 따로 실행합니다. `:params`는 입력 조건을 등록하는 Browser 명령입니다. 그다음 조회문은 첫 줄부터 세미콜론까지 한 번에 실행합니다.
- 아래 **연습본**을 열고 **Download raw file**로 내려받아 스프레드시트에서 편집합니다. 릴리스와 식별자 열은 텍스트로 엽니다. 기존 작성표에는 일부 값이 들어 있습니다.

| 작업 | 처음부터 입력 | 일부 입력된 양식 | 대조용 예시 |
|---|---|---|---|
| 202·206·207장 후보 비교 | [연습본](candidate_comparison-start.csv) | [작성표](candidate_comparison.csv) | [완성표](candidate_comparison-completed.csv) |
| 205장 업무 질문 | [연습본](cq_catalog-start.csv) | [작성표](cq_catalog.csv) | [완성표](cq_catalog-completed.csv) |
| 208~210장 출처 | — | [작성표](source_inventory.csv) | [출처 목록](source_inventory-completed.csv) |
| 211~212장 식별자 | — | [작성표](identifier_map.csv) | [식별자 지도](identifier_map-completed.csv) |

## 장표 번호별 실습

### Ch1-1 · 비교 질문을 작성하고 세 후보를 대조합니다

**195~201장**　준비된 프로젝트 루트에서 아래 명령으로 [바이오 앱](http://localhost:8502)을 엽니다. 이 모드에서는 언어 모델 응답을 고정하고 도구는 실제로 실행합니다.

```bash
DEMO_MODE=fixed_llm MCP_TRANSPORT=inprocess uv run streamlit run src/bio_target_agent/ui.py --server.port 8502
```

‘지식 그래프 + 도구’를 선택하고 ‘비소세포폐암에서 EGFR, KRAS, MET 중 먼저 검토할 표적은?’을 입력한 뒤 ‘답변 확인’을 누릅니다. ‘점수 비교’의 정책 v1 총점은 MET가 0.8739로 가장 높습니다. ‘근거 카드’의 공개 연관 점수는 EGFR이 0.8884로 가장 높습니다. 이 두 열은 계산 기준이 다릅니다. 정책 계산은 Ch6에서 다룹니다.

**202~204장**　비교표의 A2~A4에 `EGFR`, `KRAS`, `MET`를 차례로 입력합니다. B2~B4는 `MONDO_0005233`, C2~C4는 `26.09`로 맞춥니다. 오른쪽 열은 확인한 순서대로 채웁니다.

**205장**　업무 질문 연습본의 A2에 `P3-CQ-A`가 있습니다. B2에 ‘EGFR의 비소세포폐암 연관 근거와 출처는?’을 적고, 비교표 A2~C2를 질문표 C2~E2에 복사합니다.

| 칸 | 적을 값 | 확인하려는 내용 |
|---|---|---|
| F2 | 관계 탐색 | 같은 표적과 질환을 잇는 경로 |
| G2 | 그래프 | 경로를 조회할 곳 |
| H2 | 근거 유형·출처·식별자 목록 | 동료가 같은 기록을 다시 찾을 수 있는지 |
| I2 | 같은 표적·질환 경로; 공개·가상 구분 | 다른 질환이나 가상 과제를 섞지 않았는지 |

**[206장 후보 조회](slide-180.md) → 207장 검토**　비교표 D2~D4에 ‘Open Targets 연관 점수’와 조회값을 적습니다. 표적 ID와 개별 근거 ID는 다릅니다. 아직 확인하지 않은 E2·I2는 비워 두고 J2에 ‘개별 근거 ID·출처와 문헌 본문 확인 필요’를 적습니다. [완성표](candidate_comparison-completed.csv)의 E2·I2와 대조합니다. KRAS의 안전성 기록 0건은 수집 범위 안에서의 관찰입니다.

### Ch1-2 · 제공 프로젝트에서 열 파일

**208~210장**　[출처 목록](source_inventory-completed.csv) 첫 행의 파일 위치를 확인합니다. VS Code에서 제공 프로젝트를 열고 아래 경로를 파일 열기 창에 붙여 넣습니다. 파일 버전이 달라졌다면 줄 번호보다 필드와 식별자를 기준으로 찾습니다.

| 파일 | 화면에서 찾을 값 | 비교표와 대조할 내용 |
|---|---|---|
| `data/raw/opentargets/snapshot.json` | `meta.dataVersion`, `disease.id`, `retrieved_at` | 릴리스 26.09와 수집일 2026-10-26을 구분합니다. D2~D4의 값 뒤에 ‘ · 관측 2026-10-26’을 붙입니다. |
| 같은 파일 | 63행 `score`와 95~96행 EGFR | 0.8883707400322897을 소수점 넷째 자리까지 반올림하면 0.8884입니다. |
| 같은 파일 | `048e2957de9143f53700a8f7197d8bf28f0dc098` | `datasourceId`는 clinical_precedence, `literature`에는 35343187이 있습니다. |
| `data/processed/graph/nodes_Paper.json` | `35343187` | 이 기록은 번호만 있습니다. 원문은 별도 확인합니다. |
| `data/raw/pubmed/abstracts.json` | `34471232` | 제목과 초록이 있습니다. 적재한 논문 2,204건 중 146건에 초록이 있습니다. |
| `data/processed/internal/internal_pipeline.csv` | 2~3행 PRJ-ONC-012와 PRJ-ONC-045 | 서로 다른 가상 과제이며 2026-09-30 기준입니다. |
| `data/processed/crosswalk.csv` | 6행 `HER1` | 원래 표기와 표준 기호, 유전자 ID를 함께 보존합니다. |

**[211장 별칭 조회](slide-211.md) → 212장 식별자 지도**　[식별자 지도](identifier_map-completed.csv)와 `snapshot.json`의 1241~1251행을 대조합니다. 유전자 ENSG00000146648과 단백질 P00533을 구분합니다. 질환 기본 키는 MONDO_0005233이며 EFO:0003060은 교차 참조입니다.

**[213~214장 경로와 건수](slide-187.md)**　첫 조회에서 경로 한 건을 따라간 뒤 두 번째 조회에서 같은 표적·질환의 원천 전체 수와 출처별 적재 수를 읽습니다.

**[215~216장 검색과 근거 확인](slide-189.md)**　저장한 질문 `Q-G12C`를 고정하고 검색 방식만 바꿉니다. 결합 검색에서 찾은 논문 한 편에 유전자 언급과 근거 연결이 각각 몇 건인지 확인합니다.

**217장**　비교표와 업무 질문표를 함께 저장합니다. 다른 사람이 같은 자료를 찾도록 버전·수집일·원래 이름·식별자를 남깁니다. Ch2에서는 이 조건을 고정하고 이름을 맞추는 규칙을 다룹니다.
