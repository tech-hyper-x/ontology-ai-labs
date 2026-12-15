# Part 2 · Ch8 — 기준 문항 실행과 오류 분석

Ch7에서 남긴 도구 결과와 답변 검사 기록을 기대 답과 대조합니다. 18강 20분 계획이며 설치와 45문항 × 3방식 전체 실행은 별도입니다. [Ch7](../ch07/README.md)과 [환경 안내](../../setup/README.md)를 먼저 확인하세요.

아래 명령은 모두 `ontology-ai-labs/labs/mfg-bom-agent`에서 실행합니다. 기존 데이터·그래프를 재적재하거나 기준 답을 덮어쓰지 않습니다.

저장소 최상위 폴더에서 시작했다면 다음 명령으로 이동합니다. 이미 `mfg-bom-agent` 폴더에 있다면 이 단계는 건너뜁니다.

```bash
cd labs/mfg-bom-agent
```

| 촬영 순서 | 표로 보기 | 상세 결과 보기 |
|---|---|---|
| 183장 · 기준 답 검산 | [생산 대수와 금액 비교](#기준-답-표로-보기) | [기준 답의 원래 필드 확인](#기준-답-상세-보기) |
| 185장 · 응답 채점 | [도구와 답변 판정 비교](#채점-표로-보기) | [사례별 JSON 확인](#채점-상세-보기) |
| 188장 · 예상 판정 대조 | [체크 옵션으로 검증](#예상-판정과-대조하기) | [검증과 상세 출력 함께 보기](#채점-상세-보기) |

강의에서는 기본 표를 사용합니다. `--raw`를 붙이면 같은 계산과 채점 결과를 원래 필드 이름으로 볼 수 있습니다.

## 실습 작성표와 완성 예시

빈 양식을 복사해 작성하고, 같은 조건에서 나온 결과를 완성 예시와 대조합니다.

|작성표|빈 양식|완성 예시|
|---|---|---|
|평가 오류 기록|[작성표](worksheets/error-record.csv)|[작성 예시](worksheets/error-record-completed.csv)|
|평가 실행 기록|[작성표](worksheets/run-record.csv)|[작성 예시](worksheets/run-record-completed.csv)|
|새 업무 질문 설계|[작성표](worksheets/transfer-question.md)|[작성 예시](worksheets/transfer-question-completed.md)|

## 1. 조건과 기대 답 읽기

### 기준 답 표로 보기

```bash
uv run python ../../examples/part02/ch08/ch08_reference.py
```

[참조 확인 예제](../../../examples/part02/ch08/ch08_reference.py)는 `build_golden.build()`를 호출해 CSV에서 계산한 문항과 배포 문항을 비교합니다. 파일을 저장하는 `main()`은 호출하지 않습니다.

기준은 Golden Set 1.1, snapshot `a78f9eb`, 최신 판 `6b2c5a9`입니다. 문항에 지정된 과거 판·ECN은 그 조건으로 읽습니다. 45문항은 수량 10·원가 10·관계 탐색 10·Revision/ECN 8·문서 근거 7입니다.

첫 줄의 **기준 답 45문항 일치**는 CSV로 다시 계산한 결과가 배포한 기준 답과 일치한다는 뜻입니다. 이 단계에서는 에이전트를 실행하지 않습니다.

| 문항 | 검산 항목 | 생산 대수 | 기준 답 | 증감 방향 |
|---|---|---:|---:|---|
| G01 | 서보 수량 | 50대 | 200개 | - |
| G16 | 모터 단가 인상 | 100대 | 3869.10 USD | 증가 |
| G36 | 설계 변경 | 1대 | 13.98 USD | 감소 |

G16은 모터 단가가 15% 올랐을 때의 추가 부품비입니다. G36은 2023년 10월 4일 설계 변경 전후의 원가 차이입니다. 두 행은 금액과 함께 마지막 열의 증가·감소 방향까지 확인합니다.

### 기준 답 상세 보기

```bash
uv run python ../../examples/part02/ch08/ch08_reference.py --raw
```

위 세 문항의 기준 답을 파이썬 딕셔너리로 출력합니다. G01에서 `units=50`은 생산 대수, `value='200'`은 필요한 수량, `unit='ea'`는 낱개를 뜻합니다. G16과 G36에서는 `direction`이 각각 `increase`와 `decrease`인지 확인합니다. `tol`은 값 비교에 허용하는 오차입니다.

[reference.py](../../../labs/mfg-bom-agent/src/mfg_bom_agent/evaluation/reference.py)는 업무 도구와 Neo4j를 쓰지 않지만 같은 processed CSV를 사용합니다. 원천 자료 자체의 정확성은 별도로 확인해야 합니다. `scripts/build_golden.py`의 전체 실행은 기준 파일을 덮어쓰므로 이번 연습에서는 사용하지 않습니다.

## 2. 먼저 예상하고 채점하기

### 채점 표로 보기

[교육용 사례](worksheets/score-cases.json)의 응답 8개를 [채점 함수](../../../labs/mfg-bom-agent/src/mfg_bom_agent/evaluation/scoring.py)로 확인합니다. DB나 모델을 호출하지 않습니다.

```bash
uv run python ../../examples/part02/ch08/ch08_score.py
```

한 줄이 한 사례입니다. 먼저 첫 두 줄을 비교합니다. 둘 다 도구는 200개를 계산했지만, 두 번째 답변은 200팩이라고 적었습니다. 그래서 `tool_correct`는 둘 다 `true`이고 `answer_correct`만 둘째 줄에서 `false`로 바뀝니다.

| 표의 행 | 문항과 사례 | 도구 판정 `tool_correct` | 답변 판정 `answer_correct` | 오류 코드 / 검토 |
|---|---|---|---|---|
| 1 | G01 서보 수량 정상 | true | true | - |
| 2 | G01 서보 단위 오류 | true | false | wrong_unit |
| 3 | G16 모터 금액 오류 | true | false | wrong_value |
| 4 | G36 증감 방향 오류 | true | false | wrong_direction |
| 5 | G30 조립품 누락 | true | false | missing_item |
| 6 | G43 문서 인용 누락 | true | false | wrong_value |
| 7 | G01 생산 대수 불일치 | true | true | 수동 검토 |
| 8 | G43 문서 경로만 기재 | false | true | 수동 검토 |

### 예상 판정과 대조하기

188장에서는 [서보 단위 오류](worksheets/score-cases.json#L34-L56)와 [금액 방향 오류](worksheets/score-cases.json#L90-L112)를 먼저 읽습니다. 예상한 오류를 채점기가 구분하는지 확인하려면 같은 명령에 `--check`를 붙입니다.

```bash
uv run python ../../examples/part02/ch08/ch08_score.py --check
```

아래에 **예상 판정 8건 일치**가 나오면 각 사례의 채점 결과가 `expected_auto`에 적어 둔 판정과 일치한 것입니다. 두 번째와 네 번째 답변은 틀렸지만, 채점기가 각각 `wrong_unit`과 `wrong_direction`으로 잡아냈으므로 두 건 모두 일치한 사례에 포함됩니다. 이 숫자로 에이전트의 정답률을 계산할 수는 없습니다.

### 채점 상세 보기

판정 근거를 읽으려면 다음 명령을 실행합니다. 각 사례가 JSON 한 줄로 나오고 마지막에 완료 문구가 표시됩니다.

```bash
uv run python ../../examples/part02/ch08/ch08_score.py --raw
```

둘째 줄의 `quantity_wrong_unit`을 찾습니다. `expected_auto` 안에는 예상 판정이 있고, 그 밖의 `tool_correct`, `answer_correct`, `reason`은 실제 채점 결과입니다. `detail`에서 기준 답 200 ea와 답변의 200 pack을 대조합니다.

예상 판정도 함께 검사하려면 두 옵션을 같이 씁니다. 상세 출력에서는 불일치가 생기면 해당 사례와 필드를 표시하고 중단합니다.

```bash
uv run python ../../examples/part02/ch08/ch08_score.py --check --raw
```

### 표와 상세 결과의 사례 대조

|표의 행|상세 출력의 `case`|확인할 내용|
|---|---|---|
|1|quantity_correct|정상 답변과 도구 결과 일치|
|2|quantity_wrong_unit|200개를 200팩으로 작성|
|3|motor_wrong_value|도구 증가액은 맞지만 결론 금액 오류|
|4|direction_wrong|설계 변경으로 감소한 금액을 증가로 표현|
|5|path_omitted|도구 경로의 drive wheel이 결론에 없음|
|6|doc_not_cited|문서 목록에는 있지만 답변에서 인용하지 않음|
|7|quantity_condition_gap|50대 질문에 “100대에 200개”라고 답했지만 자동 채점 통과|
|8|doc_path_only_gap|문서 경로만 작성해 답변은 통과하고 근거는 실패|

마지막 두 사례는 `manual_review_required=true`입니다. 자동 통과를 업무적 정답으로 인정하지 말고 조건과 근거를 직접 확인하세요. 입력의 `expected_auto`는 현 채점기의 예상 동작을 기록한 값입니다.

191장에서는 마지막 두 줄을 다시 봅니다. G01은 질문의 50대를 답변에서 100대로 바꿨습니다. G43은 문서 경로를 적었지만 검색 결과에 해당 문서가 없어 `answer_correct=true`, `evidence_correct=false`입니다.

이 예제는 Ch7의 출력 검사를 실행하지 않아 `verification_status=not_run`입니다. 집합 문항의 도구 판정은 결론도 참고하고, 숫자 문항의 도구 판정은 값·단위 중심이므로 실제 도구 인자와 근거를 함께 확인합니다.

채점 함수 자체의 테스트까지 확인하려면 다음 명령을 실행합니다.

```bash
uv run pytest -q tests/test_evaluation.py
```

## 3. 오류 원인을 근거로 적기

기존 [평가 기록](../../../labs/mfg-bom-agent/docs/EVAL_RESULTS.md)에서 G24·G30·G43을 읽고 [오류 기록표](worksheets/error-record.csv)에 두세 건을 작성합니다.

- G24: 조립품 구성 CQ-03은 있지만 조립품 조회 도구·계획 연결이 부족합니다. 부품 식별 실패와 구분합니다.
- G30: 결론에서 `drive wheel` 누락. 도구 경로와 최종 답변을 대조합니다.
- G43: 정답 문서 `parts_list/extra_parts.md` 미검색. 대체 부품·문서 연결과 검색 결과를 확인합니다.

이 세 건은 기존 실행 기록입니다. 교육용 G43 `doc_not_cited`는 문서를 검색한 상태에서 답변 인용을 빠뜨린 별도 사례입니다. 역사적 G43의 미검색과 원인이 다릅니다. G23 공용 부품은 CQ-04로, G24의 CQ-03과 구분합니다.

`missing_item`이나 `no_evidence`는 판정 코드입니다. 근본 원인은 데이터/매핑·온톨로지/관계·도구/계획·연결/검색·답변/검사 중 근거를 보고 고릅니다. 아직 원인을 확정할 수 없으면 확인할 자료를 적으세요.

## 4. 실제 런타임의 분류·계산 경로 수정

이전 고정 모드의 G01은 `part_info`로 분류되어 50대 총소요량 대신 제품 1대의 사용량과 단가를 답했습니다. 기대 답 200 ea는 그대로 유지하고, 질문 분류와 계산 경로를 고칩니다. 현재 배포 런타임에는 해결 코드가 반영돼 있습니다.

연습용 명령은 **별도의 실제 런타임 복사본**을 만들고 두 수정 지점을 미완성으로 둡니다. 원본 프로젝트·DB·Golden Set은 변경하지 않으며 `.env`·API 키·가상환경은 복사하지 않습니다. 이미 있는 폴더는 덮어쓰지 않습니다.

```bash
uv run python ../../examples/part02/ch08/ch08_quantity_exercise.py prepare --workspace ~/ontology-ch08-work
uv run python ../../examples/part02/ch08/ch08_quantity_exercise.py check --workspace ~/ontology-ch08-work
```

macOS/Linux/WSL/PowerShell에서 같은 인자를 사용합니다. `~`는 본인의 홈 폴더입니다. 원본 프로젝트의 HTTP MCP 서버를 별도 터미널에서 실행해 두세요. 다른 포트이면 `check`에 `--mcp-url http://localhost:변경포트/mcp`를 지정합니다.

첫 검사는 미수정 상태의 실패를 보여줍니다. G01~G06이 `wrong_value`인 것이 출발점입니다. 그다음 **복사본**의 다음 두 실제 모듈만 편집합니다.

1. `src/mfg_bom_agent/workflows/plan.py`: TODO 분류에서 `required_quantity`와 질문의 `units`를 보존합니다. 구매 팩·단종·단가 변경 유형의 우선순위는 유지합니다.
2. `src/mfg_bom_agent/workflows/skills.py`: TODO 경로에서 `where_used` → `bom_explode(part, units, revision, scope="all")`를 호출하고 모든 투입 내역의 `required_each`를 합칩니다. 값·단위 ea·인자·판·산식을 `CalcResult`에 담습니다. 해당 판에 내역이 없으면 0으로 확정하지 않습니다.

유형 선언·필수 입력·스킬 대응·부품 식별 등록은 복사본에 준비돼 있습니다. 생산 대수가 없으면 되묻도록 유지합니다. 새 유형의 배포 구현 전체는 [plan.py](../../../labs/mfg-bom-agent/src/mfg_bom_agent/workflows/plan.py), [skills.py](../../../labs/mfg-bom-agent/src/mfg_bom_agent/workflows/skills.py), [bom_agent.py](../../../labs/mfg-bom-agent/src/mfg_bom_agent/workflows/bom_agent.py)에서 대조합니다.

### 요청 1 파일 확인

오른쪽 터미널은 원래 저장소의 `labs/mfg-bom-agent`에 둡니다. 클로드 코드에서 `prepare`가 출력한 **개인 작업 폴더**를 엽니다. 기본 경로는 `~/ontology-ch08-work`입니다. 폴더 이름을 바꿨다면 출력에 나온 경로를 사용합니다.

왼쪽 대화창에 아래 요청을 보냅니다.

```text
현재 작업 폴더의 src/mfg_bom_agent/workflows/plan.py와 src/mfg_bom_agent/workflows/skills.py를 열어 주세요. 먼저 두 파일에 총소요량 실습용 TODO가 하나씩 있는지 확인해 주세요. 없으면 작업을 멈춰 주세요. G01 질문 “로버 50대를 만들 때 서보 2000-0025-0002 은(는) 낱개로 몇 개 필요한가?”을 따라가며 rule_plan에서 질문 유형과 생산 대수가 어떻게 바뀌는지, run_skill에서 어떤 호출이 빠졌는지 줄 번호와 함께 설명해 주세요. 아직 파일을 수정하거나 실행하지 마세요.
```

[작업본 생성 코드](../../../examples/part02/ch08/ch08_quantity_exercise.py#L41-L65)를 보면 두 곳이 바뀝니다. 복사본의 `plan.py`에서는 `part_info`와 `units=None`을, `skills.py`에서는 `required_quantity` 아래의 `NotImplementedError`를 확인합니다. 두 TODO가 보이지 않으면 수정하기 전에 작업 폴더를 다시 확인합니다.

### 요청 2 경로 수정

같은 대화창에서 아래 요청을 보냅니다. 두 파일의 변경 내역을 확인한 뒤 193장에서 다시 검사합니다.

```text
방금 확인한 실습 복사본에서 plan.py와 skills.py의 총소요량 TODO 두 곳만 수정하고 저장해 주세요. rule_plan은 총소요량 질문을 required_quantity로 분류하고 부품과 생산 대수를 유지해 주세요. 대수가 없으면 기존처럼 되묻게 해 주세요. run_skill에서는 같은 품번과 개정판으로 where_used를 먼저 호출한 다음 bom_explode에 생산 대수와 scope="all"을 전달해 주세요. 모든 투입 행의 required_each를 합산해 CalcResult에 값, 단위 ea, 입력값, 개정판과 산식을 남겨 주세요. 투입 내역이 없으면 0개로 단정하지 마세요. 다른 질문의 분기, 원본 저장소, Golden Set과 채점기는 그대로 두세요. 변경한 부분만 보여 주세요. 검사는 제가 실행하겠습니다.
```

오른쪽 터미널로 돌아와 원래 저장소의 `labs/mfg-bom-agent`에서 아래 ‘수정 후 새 실행과 관련 문항 회귀’의 `check` 명령을 실행합니다. `--workspace`에는 수정 전에 검사한 폴더를 그대로 지정합니다. `prepare`는 다시 실행하지 않습니다.

강의 시간은 강사의 수정·확인 시연 기준입니다. 수강생의 코드 작성은 일시정지 후 완료합니다. [해결 코드의 회귀 테스트](../../../labs/mfg-bom-agent/tests/test_quantity_route.py)는 대수 누락 되묻기, 다중 라인 합산, 내역 없음, 구매·단종·단가 변경·사용처 경로 유지를 확인합니다.

## 5. 수정 후 새 실행과 관련 문항 회귀 — 본 실습

```bash
uv run python ../../examples/part02/ch08/ch08_quantity_exercise.py check --workspace ~/ontology-ch08-work
```

복사본의 실제 워크플로가 실행됩니다. `fixed_llm`으로 모델 응답을 고정하고 기존 로컬 MCP 도구를 호출하므로 이 과제는 모델 API를 호출하지 않습니다. 단순 fixture 채점이나 저장 응답 재채점이 아닙니다.

검사 문항은 수량 G01~G10과 원가 G16·관계 G30입니다. `tool_correct`와 `answer_correct`가 모두 맞아야 명령이 통과합니다. 2026-11-08 검수에서는 동일 실습 복사본이 **미수정 6/12 → 해결 코드 적용 후 12/12**, G01은 `part_info`/대수 누락에서 `required_quantity`/50대·200 ea로 바뀌었습니다. 고정 모드의 이 12문항 결과이며 실제 모델 전체 성능이나 45문항 전체 정답률은 아닙니다.

각 새 실행은 복사본의 `outputs/eval/<실행ID>/`에 `results.csv`, `responses.jsonl`, `report.md`, `meta.json`을 남깁니다. [실행 기록표](worksheets/run-record.csv)에 수정 전후 폴더·코드 변경·입력·판·도구/답변 판정을 기록하고, G01을 고친 뒤 구매·원가·관계 질문도 유지되는지 확인합니다. 원본 서버를 변경한 것이 아니라 복사본의 에이전트 경로를 수정한 실습입니다.

### 저장 응답 재채점 — 별도 확인

`--rescore`는 저장된 답변을 다시 채점하며 모델·도구를 새로 실행하지 않습니다. 복사본에서 생성한 본인 결과를 재채점하려면 복사본 프로젝트에서 아래 명령을 실행합니다. 새 실행·재채점 폴더는 따로 보관합니다.

```bash
uv run python scripts/run_eval.py --rescore outputs/eval/본인의실행ID --ids G01,G16,G30 --modes kg_tools
```

## 6. 새로운 질문 한 개를 직접 설계하기

[작성 표](worksheets/transfer-question.md)에 부품·생산 대수·판 중 한 조건을 바꾼 질문을 적습니다. 필요한 자료·개체/관계·도구/인자·기대 결과를 먼저 정하고 Neo4j 조회와 도구 반환값을 같은 조건으로 대조합니다. “표 조회로 충분한지, 관계와 이력을 추적해야 하는지”를 설명하세요. 지원하지 않는 질문이면 필요한 설계와 검증 계획을 남깁니다. 수강생 작성·추가 실행은 일시정지 후 진행합니다.

응답 작업본의 `path_omitted` 문장을 편집하는 기존 연습은 선택 보충으로 활용할 수 있습니다. 한 응답의 편집을 실제 런타임 개선으로 설명하지 않습니다.

### 전체 평가 — 선택 실습

전체 선택 실행은 `uv run python scripts/run_eval.py`로 45문항 × 3방식을 실행합니다. RAG·LLM 단독은 실제 모델을 호출하며 `fixed_llm`이 전체 세 방식을 오프라인으로 바꾸지는 않습니다. 지식 그래프 고정 모드의 검색도 임베딩 API를 사용할 수 있습니다.

비교 결과에는 제공 데이터·도구·시스템 지시를 함께 적습니다. 현재 LLM 단독 지시에는 추정 수치 요청이 있어 일반 모델의 최선 성능 비교로 확대할 수 없습니다. v1과 v2 채점 결과를 직접 비교하지 않습니다. 최신 출력 검사와 함께 45문항을 새로 실행한 성능을 기존 보고서 수치로 대신하지 않습니다.

[실행 기록표](worksheets/run-record.csv)에 데이터·판·Golden·채점 버전·실행 모드·모델·코드 버전을 남깁니다. 재채점 meta는 현재 설정도 기록하므로 원본 meta와 응답의 context/sources도 보존하세요. 전체 정답률과 보류율의 분모를 남기고, 도구 지표가 없는 방식의 null을 오답으로 세지 않습니다.

## 산출물

예상·실제 판정 비교, 오류 원인, 실제 런타임 수정본과 회귀 결과, 새로운 질문 설계 표를 저장합니다. Part 3에서는 이 절차를 주장·근거·출처 연결에 적용합니다. 실제 권한·계보·감사 설계는 Part 4에서 다룹니다.

## 장표 번호별 실습

- [183장 · 동일 조건의 독립 참조 계산](slide-159.md)
- [188장 · 예상 판정과 실제 채점 결과의 대조](slide-164.md)
- [192장 · 총소요량 질문의 분류·실행 경로 수정](slide-168.md)
- [193장 · 수정 후 동일·관련 문항의 회귀 검증](slide-169.md)
