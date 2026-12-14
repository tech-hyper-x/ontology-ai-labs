# Part 2 · Ch7 — 계산·검증 에이전트 구현

Ch6에서 직접 호출한 계산 도구를 질문별 실행으로 연결합니다. 16강은 질문 구조화·되묻기·호출 분기, 17강은 답변 근거와 수치 검사입니다. 각각 20분·15분 계획이며, 설치와 추가 연습은 별도입니다.

모든 명령은 `ontology-ai-labs/labs/mfg-bom-agent`에서 실행합니다. [환경 안내](../../setup/README.md)와 [Ch6](../ch06/README.md)를 먼저 확인하세요. Ch7에서는 DB를 재적재하거나 색인을 다시 만들지 않습니다.

각 예제의 **전체 결과 보기**와 **요약 결과 보기** 중 하나를 골라 실행합니다. 두 명령은 같은 요청을 각각 새로 실행합니다. 요약은 macOS·Linux·WSL 터미널에서 출력 중 필요한 줄만 골라 보여 줍니다. 결과가 비거나 예상과 다르면 전체 출력에서 오류와 입력값을 확인합니다. API를 사용하는 예제는 실행할 때마다 비용이 발생할 수 있습니다.

## 실습 작성표와 완성 예시

빈 양식을 복사해 작성하고, 같은 조건에서 나온 결과를 완성 예시와 대조합니다.

|작성표|빈 양식|완성 예시|
|---|---|---|
|질문·도구 경로 기록|[작성표](worksheets/route-record.csv)|[작성 예시](worksheets/route-record-completed.csv)|
|답변 검증 기록|[작성표](worksheets/verification-record.csv)|[작성 예시](worksheets/verification-record-completed.csv)|

## 16강 · 질문에서 도구 실행까지

### 162장 · 서보 50대분으로 실행 경로 확인하기

Ch6에서 직접 호출한 도구를 이번에는 질문 한 문장으로 실행합니다. [실행 예제](../../../examples/part02/ch07/ch07_run.py)가 기본으로 쓰는 판은 `6b2c5a9`입니다. Neo4j와 실습 데이터가 준비된 상태에서 시작합니다. 로컬 기본값 `inprocess`는 프로세스 안에서 MCP 서버에 연결하고, `http` 설정은 실행 중인 별도 MCP 서버를 사용합니다.

#### 서보 50대분 실행 명령

요약에서 화살표 세 줄을 먼저 보고 `status`가 `completed`인지와 서보 수량 `200 ea`를 확인합니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_run.py --question "로버 50대를 만들려면 서보가 몇 개 필요합니까?"
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_run.py --question "로버 50대를 만들려면 서보가 몇 개 필요합니까?" | sed -En '/"type": "tool_started"/s/^.*"tool": "([^"]+)".*/→ \1/p; /^몇 대|^  "(run_id|status|intent|trace)"|^      "(label|value|unit)"|^    "url":/p'
```

`tool_started`를 순서대로 읽으면 `find_part → where_used → bom_explode`가 나옵니다. 최종 응답의 `calculations`에서 ‘필요 서보 수량 (50대)’의 값 `200`과 단위 `ea`를 확인합니다. 이어지는 모터 단가 질문에서는 마지막 호출이 `change_impact`로 달라집니다.

### 1. 질문을 계산 조건으로 바꾸기

#### 164장 모터 질문 해석

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_plan.py
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_plan.py | sed -En '/^  "mode"|^    "(intent|units|percent|change_ref)"/p; /^    "part_terms": \[$/,/^    \]/p'
```

#### 생산 대수가 없는 서보 질문

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_plan.py --question "서보 2000-0025-0002 단종 시 대체 후보는?"
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_plan.py --question "서보 2000-0025-0002 단종 시 대체 후보는?" | sed -En '/^  "mode"|^    "(intent|units|percent|change_ref)"/p; /^    "part_terms": \[$/,/^    \]/p'
```

#### 170장 날짜만 있는 질문

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_plan.py --question "2024-06 원가 차이는?"
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_plan.py --question "2024-06 원가 차이는?" | sed -En '/^  "mode"|^    "(intent|units|percent|change_ref)"/p; /^    "part_terms": \[$/,/^    \]/p'
```

기본 해석기는 `rule_plan`입니다. 모터 질문에서 `price_change`, 품번 `5203-2402-0027`, 100대, 변경률 15를 추출하는지 확인합니다. 서보 질문의 `units`는 `null`입니다. 날짜만 있는 마지막 질문은 현재 규칙에서 `cost`로 분류됩니다.

실제 모델의 계획은 다음 선택 명령으로 확인합니다. 본인의 API 설정과 사용료가 필요하며, 규칙 해석 결과와 다를 수 있습니다.

#### 선택 실습 모델로 질문 해석

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_plan.py --llm
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_plan.py --llm | sed -En '/^  "mode"|^    "(intent|units|percent|change_ref)"/p; /^    "part_terms": \[$/,/^    \]/p'
```

유형과 조건은 `QuestionPlan`, 일반 조회 판은 `RunContext.revision`에 있습니다. 계획의 `change_ref`는 ECN·판 변경 비교를 위한 참조입니다.

### 2. 질문별 경로를 코드와 대조하기

[plan.py](../../../labs/mfg-bom-agent/src/mfg_bom_agent/workflows/plan.py), [skills.py](../../../labs/mfg-bom-agent/src/mfg_bom_agent/workflows/skills.py), [bom_agent.py](../../../labs/mfg-bom-agent/src/mfg_bom_agent/workflows/bom_agent.py)를 읽고 [경로 기록표](worksheets/route-record.csv)를 작성합니다.

|질문|현재 주요 MCP 호출|
|---|---|
|제품 전체 원가|cost_rollup|
|모터 단가 변경|find_part → where_used → change_impact|
|서보 단종|find_part → where_used → bom_explode → supply_risk → cost_rollup → search_docs|
|코너 휠 증상|search_docs → where_used → cost_rollup|

LLM은 유형과 조건을 구조화하고, Python 분기는 도구 순서를 결정합니다. 스킬 문서는 계획·답변의 업무 기준이며, 문서만 고쳐도 호출 코드가 바뀌는 것은 아닙니다. 스킬 내용은 캐시되므로 문서를 수정한 뒤 실행 프로세스를 재시작합니다. 문서의 요약과 호출 순서가 다르면 실제 코드를 기준으로 기록합니다.

### 3. 생산 대수를 되묻고 같은 실행에서 이어가기

#### 167장 서보 단종과 생산 대수 보완

`--answer 50`이 되묻기에 자동으로 응답합니다. 직접 입력하려면 **전체 결과 보기**에서 `--answer 50`을 빼고 실행합니다. 문서 검색에 임베딩 API를 사용할 수 있습니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_run.py --question "서보 2000-0025-0002 단종 시 대체 후보는?" --answer 50
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_run.py --question "서보 2000-0025-0002 단종 시 대체 후보는?" --answer 50 | sed -En '/"type": "tool_started"/s/^.*"tool": "([^"]+)".*/→ \1/p; /^몇 대|^  "(run_id|status|intent|trace)"/p; /"label": "필요 서보 수량/,/^      "unit":/p'
```

첫 질문에는 생산 대수가 없습니다. 터미널에서 `input_requested`와 ‘몇 대 기준으로 계산할까요?’를 확인합니다. `needs_input`은 [실행 코드 24~29행](../../../examples/part02/ch07/ch07_run.py#L24-L29)이 처리하는 중간 상태입니다. `--answer 50`은 이때 보낼 답입니다. 같은 프로세스와 실행 번호에서 재개한 뒤 `completed`와 서보 200개를 확인합니다.

### 4. 호출 분기 두 개 작성하기

```bash
uv run python ../../examples/part02/ch07/ch07_route.py
```

[작성 파일](../../../examples/part02/ch07/ch07_route.py)의 `execute`는 처음에 `NotImplementedError`를 냅니다. 준비된 계획을 받아 다음 두 분기를 구현하세요.

- `cost`: `cost_rollup(units, revision)`만 호출합니다.
- `price_change`: `where_used(part, revision)` 다음에 `change_impact(change_type="price_percent", part, value=percent, units, revision)`를 호출합니다.

#### 요청 1 파일 확인

클로드 코드에서 `ontology-ai-labs`를 작업 폴더로 엽니다. 아래 문장을 복사해 왼쪽 대화창에 보냅니다.

```text
examples/part02/ch07/ch07_route.py 파일을 열어 주세요. 4행 execute와 19행 check의 예상 호출 순서와 입력값을 보여 주세요. 아직 파일을 수정하지 마세요.
```

[4~7행](../../../examples/part02/ch07/ch07_route.py#L4-L7)에서 작성할 함수를 확인합니다. [19~34행](../../../examples/part02/ch07/ch07_route.py#L19-L34)의 검사 순서는 모터 단가 변경, 전체 원가 순입니다.

#### 요청 2 함수 구현

첫 응답에서 호출 순서와 입력값을 확인한 뒤, 같은 대화창에 아래 문장을 보냅니다.

```text
examples/part02/ch07/ch07_route.py의 execute 함수만 구현해 주세요. cost는 cost_rollup(units, revision)만 호출하고 price_change는 where_used(part, revision) 다음에 change_impact(change_type="price_percent", part, value=plan["percent"], units, revision)를 호출해 주세요. gateway.call을 쓰고 FakeGateway와 check, 기대값은 그대로 두세요.
```

변경 내역에서 `execute` 본문만 바뀌었는지 확인합니다. 저장이 끝나면 오른쪽 터미널의 `labs/mfg-bom-agent`에서 같은 명령을 다시 실행합니다.

```bash
uv run python ../../examples/part02/ch07/ch07_route.py
```

첫 번째 통과 줄에서 `where_used → change_impact`와 변경률 15, 생산 대수 100, 개정판 `6b2c5a9`를 확인합니다. 둘째 줄은 `cost_rollup` 한 번만 호출합니다. 검사 후 [해설](../../../examples/part02/ch07/ch07_route_solution.py#L5-L12)과 비교합니다.

이 연습의 `FakeGateway`는 호출 순서와 인자만 기록합니다. 품번 식별과 입력 확인이 끝난 계획을 사용하는 작은 연습입니다. 실제 연결은 다음 단계에서 확인합니다.

### 5. 모터 단가 변경을 실제 도구로 계산하기

#### 169장 모터 부품비 계산

요약에서 `change_impact` 바로 아래의 입력값과 최종 계산 금액을 대조합니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_run.py
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_run.py | sed -En '/"type": "tool_started".*"tool": "change_impact"/ { s/^.*"inputs": (\{.*\})\}$/\1/; h; s/.*/→ change_impact/p; g; p; d; }; /"type": "tool_started"/s/^.*"tool": "([^"]+)".*/→ \1/p; /^몇 대|^  "(run_id|status|intent|trace)"/p; /"label": "추가 모터 부품비/,/^      "unit":/p'
```

[호출 분기 연습](../../../examples/part02/ch07/ch07_route.py)에서는 확정된 품번으로 시작했습니다. 실제 실행에서는 `find_part`로 품번을 먼저 확인합니다. `where_used` 다음 `change_impact` 입력에서 `value="15"`, `units=100`, `revision="6b2c5a9"`를 확인합니다. 추가 모터 부품비의 기대값은 **3,869.10 USD**입니다. 기록표 H2에 실제 호출 순서, I2에 누락 항목, J2에 실행 방식과 결과를 적습니다.

기본 `fixed_llm`은 규칙 계획·정형 답변을 사용하며 도구는 실제 실행합니다. 단종·증상 경로의 `search_docs`는 임베딩 API를 호출할 수 있습니다. 실제 모델의 계획·답변은 `--demo-mode none`으로 확인합니다. `canned`는 런타임의 저장 예시이며 이 CLI의 선택에서는 제외했습니다. 연결 실패는 실패로 기록하고, 저장 예시를 현재 연결 성공의 증거로 사용하지 않습니다.

현재 정책에서 `cost`·`price_change`·`revision_change`는 생산 대수 기본값 1을 사용합니다. `discontinue`·`purchase_quantity`에서는 생산 대수가 필수입니다. 계획의 유형을 먼저 읽고, 되물은 항목과 기본값으로 사용한 항목을 구분해 기록하세요.

### 6. 선택 실습 · Langfuse에서 같은 실행 추적하기

Ch3에서 연결한 Langfuse를 실제 실행 기록과 연결합니다. 위 기본 명령의 `fixed_llm`은 실제 도구를 호출하지만 **Langfuse 트레이스는 생성하지 않습니다**. `audit_path`의 로컬 JSONL과 구분하세요.

본인의 모델 API와 [Langfuse 프로젝트 설정](../../setup/README.md)이 준비되면 같은 모터 질문을 실제 모델 모드로 실행합니다. API 사용료가 발생합니다.

#### 169장 실제 모델 추적

같은 실행을 찾으려면 `run_id`와 `trace.url`을 함께 확인합니다. 추적 주소가 없으면 Langfuse 설정과 실행 상태를 확인합니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_run.py --demo-mode none
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_run.py --demo-mode none | sed -En '/"type": "tool_started"/s/^.*"tool": "([^"]+)".*/→ \1/p; /^몇 대|^  "(run_id|status|intent|trace)"|^      "(label|value|unit)"|^    "url":/p'
```

1. 최종 응답의 `run_id`와 `trace.url`을 확인하고 URL을 새 창에서 엽니다. 앱에서는 **Langfuse 트레이스 열기 ↗**를 사용할 수 있습니다.
2. 트레이스 metadata의 `run_id`가 방금 실행과 같은지 확인합니다.
3. 질문 해석, 도구 호출, 답변 생성의 실제 관측 기록을 펼쳐 입력·출력과 소요시간을 읽습니다. 표시 이름과 순서는 실제 실행에 따라 확인합니다.
4. `plan`의 출력에서 `intent=price_change`, 품번·100대·15%를 확인하고, `act`의 출력 `skill_out.calculations`에서 입력 조건·판·반환 금액을 대조합니다. 같은 조건의 기대 증가액은 `3869.10 USD`입니다. 개별 `change_impact` 항목의 입력·출력이 비어 있으면 이 상위 단계와 터미널 `tool_started`/`tool_finished`를 함께 봅니다. 원래 도구 인자의 변경률 키는 `value`, 계산 결과의 `inputs`에는 `percent`로 기록됩니다.
5. 답변이 이 결과를 어떻게 인용했는지 확인하고 실행 번호·트레이스 주소·지연 단계·대조 결과를 경로 기록표에 남깁니다.

중첩 계측으로 같은 이름의 도구·모델 항목이 두 겹 보일 수 있습니다. 실제 호출 수는 응답의 `tool_calls`와 이벤트 `call_id`로 확인하고, 부모·자식 항목의 토큰이나 비용을 중복 합산하지 않습니다. 2026-11-08 모터 예제 실제 모델 실행에서는 도구 3회, 답변 검사 통과, 증가액 `3869.10 USD`, 동일 실행 번호의 Langfuse 저장까지 확인했습니다. 이 단일 사례를 전체 정답률로 해석하지 않습니다.

`trace=null`이거나 화면에 기록이 없으면 성공으로 처리하지 않습니다. 실제 키는 노출하지 말고 프로젝트 키·주소·수집 상태를 점검하세요. 로컬 `audit_path`에서는 도구 입력과 출력을 확인할 수 있습니다. `scripts/langfuse_demo.py --mock`은 별도의 계측 데모이며 실제 에이전트 실행 트레이스를 대신하지 않습니다.

## 17강 · 답변에 오류를 넣어 검사하기

#### 177장 기본 답변 검사

요약에서는 사례별 예상 판정과 실제 판정을 비교합니다. 원인을 찾으려면 전체 출력의 `issues`와 `checks`를 읽습니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_verify.py
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_verify.py | sed -En 's/^\{"case": "([^"]+)", "expected": "([^"]+)", "actual": "([^"]+)".*/\1  expected=\2  actual=\3/p; /^모든 사례/p'
```

이 예제는 실제 [verify 함수](../../../labs/mfg-bom-agent/src/mfg_bom_agent/workflows/answer.py)를 작은 입력으로 검사합니다. DB·LLM 없이 실행하며 원천 데이터와 그래프를 수정하지 않습니다. 정답 1건과 오류 6건의 `expected`·`actual`·`checks`·`issues`를 읽습니다.

|오류|입력한 답변|
|---|---|
|값|1대당 4개를 2개로 작성|
|단위|낱개 200개를 200팩으로 작성|
|조건|50대 계산을 100대 요청에 인용|
|방향|검사용 -13.98달러 차이를 증가라고 작성|
|미확인 값|추가 비용 null을 0달러로 작성|
|인용 누락|계산값은 있지만 cited가 없음|

`-13.98`은 별도의 검사용 가상 값이며 Ch6 모터 인상액과 무관합니다. 서보 경로의 검사 입력은 조립품당 2개·팩 크기 1·배수 2로, 제품당 4개입니다.

#### 177장 개인 사례 복사

[사례 파일](worksheets/answer-cases.json)을 복사한 뒤 [검사 기록표](worksheets/verification-record.csv)에 예상 판정과 이유를 적습니다. 기존 사본은 덮어쓰지 않습니다.

```bash
cp -n ../../docs/part02/ch07/worksheets/answer-cases.json ./answer-cases-practice.json
```

사본의 배열에 `correct` 객체를 복제합니다. `label`과 `value`는 유지하고 `id`는 `practice_wrong_unit`, `headline`은 “로봇 차량 50대에 서보 200팩이 필요합니다.”, `unit`은 `pack`, `expected`는 `failed`로 바꿔 저장합니다. 실제 소요량의 단위는 낱개입니다.

#### 177장 개인 사례 재검사

새 사례의 `actual`이 `failed`인지 확인하고 전체 출력의 `issues`에서 단위 오류를 찾습니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_verify.py --cases ./answer-cases-practice.json
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch07/ch07_verify.py --cases ./answer-cases-practice.json | sed -En 's/^\{"case": "([^"]+)", "expected": "([^"]+)", "actual": "([^"]+)".*/\1  expected=\2  actual=\3/p; /^모든 사례/p'
```

WSL/Linux/macOS 터미널 기준입니다. 기존 기대값과 런타임 검사기는 유지합니다. 잘못된 답변을 `failed`로 탐지하면 과제 검사는 통과한 것입니다. 추가한 문장에서 예상과 다르면 어떤 표현을 검사하지 못했는지 기록하세요.

### 추가 검사

```bash
uv run python scripts/exercise.py ch7_2_answer
```

```bash
uv run pytest -q tests/test_verify.py tests/test_agent.py -k 'not workflow'
```

## 재작성·보류와 검사 범위

실제 `none` 모드에서는 검사 실패 → 오류 피드백으로 1회 재작성 → 같은 기준으로 재검사를 진행합니다. 계속 실패하면 `withheld`로 LLM 문장을 내리고 도구 계산 결과를 중심으로 표시합니다. `fixed_llm`에서는 실제 모델 재작성을 하지 않습니다. `ch07_verify.py`는 검사 함수만 실행하므로 전체 재작성 흐름의 통합 검증은 아닙니다.

`passed`는 검사 범위 내 일치, `failed`는 불일치, `not_run`은 계산 결과 등 대조 대상이 없음을 뜻합니다. 계산값이 있는데 인용이 0건이면 실패입니다. `keep_real_quotes`는 인용문이 제공 발췌에 없으면 비우지만 문서의 의미를 검증하지는 않습니다. 수치 검사와 별도로 고장 원인·교체 적합성을 검토해야 합니다. 판 미지정을 허용하는 등 현재 계약의 한계도 함께 기록합니다.

앱의 계산 내역·부품 사용 위치·참고 문서·처리 과정으로 돌아가 근거를 확인하세요. 역할 선택은 실제 인증·인가 구현이 아니며 권한 설계는 Part 4에서 다룹니다.

## Ch8에 넘길 결과

계획·호출 경로표, 되묻기·재개 기록, 작성한 호출 분기, 오류 사례·검사 기록을 저장합니다. Ch8에서는 GoldenSet 45문항과 독립 reference를 사용해 데이터·온톨로지·도구/스킬·답변/검사 오류를 나눕니다. CQ-03/04의 전용 도구 누락도 개선 대상으로 남깁니다.

[강사용 진행 메모](INSTRUCTOR.md)

## 장표 번호별 실습

- [164장 · 업무 질문의 계산 조건 구조화](slide-142.md)
- [168장 · 질문 유형별 도구 호출 분기 작성](slide-146.md)
- [169장 · 도구 실행과 Langfuse 기록의 대조](slide-147.md)
- [177장 · 오류 답변의 예상 판정과 검사 결과](slide-154.md)
