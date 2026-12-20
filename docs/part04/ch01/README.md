# Part 4 Ch1 · 접근 권한, 데이터 계보와 감사 기록

[Part 3 마지막 검토](../../part03/ch08/summary.md)에서 만든 후보 비교표를 다른 팀에 전달하려 합니다. 요청받은 자료는 논문 목록입니다. 검토 담당자에게만 허용한 가상 과제 정보가 섞이지 않도록 전달본을 만들어 봅니다.

## 334~336장 · 시작하기

| 작성표 | 직접 채우기 | 수업과 같은 상태로 시작 | 결과 대조 |
|---|---|---|---|
| 337장 · 공유 범위 | [시작표](../../../examples/part04/ch01/access-start.csv) | [촬영본](../../../examples/part04/ch01/access-demo.csv) | [완성표](../../../examples/part04/ch01/access-completed.csv) |
| 338장 · 점수의 계보 | [시작표](../../../examples/part04/ch01/lineage-start.csv) | [촬영본](../../../examples/part04/ch01/lineage-demo.csv) | [완성표](../../../examples/part04/ch01/lineage-completed.csv) |
| 342장 · 감사 확인 | [시작표](../../../examples/part04/ch01/audit-check-start.csv) | [촬영본](../../../examples/part04/ch01/audit-check-demo.csv) | [완성표](../../../examples/part04/ch01/audit-check-completed.csv) |

촬영본 세 개를 열어 **Download raw file**로 사본을 저장합니다. 엑셀이나 스프레드시트에서 첫 행을 머리글로 유지하고 값을 입력합니다. 버전·날짜·번호는 텍스트로 가져오면 원래 표기가 유지됩니다.

- GitHub 자료만 사용하는 경우 [실행 기록](../../../examples/part04/ch01/trace.md)과 아래의 공개용 대조 명령으로 진행합니다. 데이터베이스나 API 키는 필요하지 않습니다.
- 강의용 바이오 프로젝트가 있는 경우 VS Code에서 `실습코드/bio-target-agent`를 열고 터미널의 작업 폴더도 같은 곳으로 맞춥니다. 아래 강의용 명령 두 개는 이 폴더를 기준으로 합니다. 실제 설정 파일과 원본 로그는 화면에 띄우지 않습니다.

## 337장 · 다른 팀 검토자의 권한표

문서 검색에서 기획서를 제외해도 표적과 연결된 과제 노드나 `check_internal`의 응답에 같은 이름이 남을 수 있습니다. 이 표는 수업에서 설계하는 정책 예시입니다.

1. [권한 촬영본](../../../examples/part04/ch01/access-demo.csv)의 B3에서 그래프 조회, C3에서 내부 과제 노드를 확인합니다.
2. D3에 **과제명과 내부 ID 비공개**를 적습니다. 다른 표와 연결할 수 있는 번호도 확인합니다.
3. E3에 **공개 문헌만 공유**를 적습니다. 아래 도구 행에서 검토 상태도 제외했는지 봅니다.

<a id="score"></a>

## 338장 · 점수 확인

**강의용 바이오 프로젝트**의 터미널에서 아래 한 줄을 실행합니다. 지난 [Ch7에서 확인한 점수](../../part03/ch07/pairs.md)를 다시 읽습니다.

```bash
uv run python scripts/ch07_trace.py score
```

상단 실행 번호 `160814-bbf90b`를 확인합니다. 41행의 `score_target`과 정책 `v1`, 42행의 `MET 0.8739`를 짚습니다. 자료 버전과 수집일은 [실행 조건](../../../examples/part04/ch01/trace.md)에서 찾습니다.

| 계보 촬영본 | 입력 | 근거 |
|---|---|---|
| A2·B2 | MET · 0.8739 | 응답 42행에서 미리 옮긴 값 |
| C2 | 26.09 | 1행 release |
| D2 | 2026-10-26 | 1행 retrieved_at |
| E2 | bio-0.1 | 1행 dataset_version |
| F2 | v1 | 41행 입력 policy |
| G2 | score_target | 41행 tool |

## 339장 · 호출 한 쌍과 전체 실행 구분

**공개 기록으로 대조하기**

338장에서 작성한 표를 저장합니다. 실행 번호는 질문 한 건의 전체 과정에, 호출 번호는 그 안의 도구 요청과 응답 한 쌍에 붙습니다. 강의용 터미널은 그대로 두고 두 번째 터미널을 엽니다. `ontology-ai-labs` 최상위 폴더에서 아래 명령을 실행합니다. [공개용 코드](../../../examples/part04/ch01/check_trace.py)가 발췌본과 계보 완성표를 비교합니다.

```bash
python3 examples/part04/ch01/check_trace.py
```

마지막의 `계보표 2행 일치`는 공개 발췌본과 저장소의 `lineage-completed.csv`를 비교한 결과입니다. 직접 작성한 사본은 자동으로 읽지 않으므로 사본의 C2~G2를 [완성표](../../../examples/part04/ch01/lineage-completed.csv)와 비교합니다.

위 공개 예제의 출력에서 41과 42 옆에 같은 호출 번호가 있는지 확인합니다. 48과 49는 인용 검토와 종료 기록입니다.

[실행 기록](../../../examples/part04/ch01/trace.md)의 요청과 응답에서 호출 번호 `7f6e3c73`을 찾습니다. E41과 E42는 서로 다른 이벤트입니다. 계산 응답의 `ok`, 인용 검토에서 제외된 한 건, 마지막 실행 상태 `completed`를 차례로 읽습니다.

<a id="code"></a>

## 340장 · 사용자를 확인할 수 있는 범위

VS Code에서 ⌘P로 아래 경로를 한 줄씩 엽니다. 줄 번호는 강의용 바이오 프로젝트 기준입니다. GitHub에서 진행할 때는 오른쪽 설명과 [원본 1행의 발췌](../../../examples/part04/ch01/trace.md)를 대조합니다.

| 경로와 시작 행 | 함수 | 가리킬 곳 |
|---|---|---|
| `src/bio_target_agent/audit.py:78` | write_event | 80~82행. run_id는 실행별, event_id는 행별로 구분합니다. ts는 기록 시각입니다. actor.role은 업무명이고 authenticated는 false로 고정돼 있습니다. |
| `src/bio_target_agent/audit.py:96` | on_event | 100~110행. 요청의 inputs와 결과의 summary·meta, 실패 정보가 나뉩니다. |
| `src/bio_target_agent/audit.py:49` | redact | 53~54행. 지정한 키와 문자열 패턴을 가립니다. 자유 입력에 적힌 과제명은 따로 검토합니다. |

<a id="test"></a>

## 341장 · 저장 실패를 발견하는지 검사

**강의용 바이오 프로젝트**에서 `tests/test_audit.py:85`와 `tests/test_audit.py:109`를 엽니다. 첫 검사는 예시 비밀값이 기록에 남는지, 둘째 검사는 임시 경로에 기록하지 못한 경우를 확인합니다.

```bash
uv run python -m pytest -q tests/test_audit.py::test_a04_secrets_are_not_logged tests/test_audit.py::test_a05_audit_write_failure_keeps_answer
```

기대 출력은 `2 passed`입니다. 상태값은 터미널 대신 테스트 파일에서 읽습니다.

| 확인한 줄 | 예상 상태 | 해석 |
|---|---|---|
| 114행 · resp.status | completed | 사용자 답변이 남아 있습니다. |
| 115행 · resp.audit.status | failed | 기록 실패 표시와 오류 사유가 남았습니다. |

의도한 두 상태가 함께 확인돼야 두 번째 검사가 통과합니다. 339장의 실행과 별개로 임시 경로에서 재현한 상황입니다. GitHub 자료만 있을 때는 이 표로 두 상태를 대조합니다.

## 342장 · 감사 확인표에 판단 남기기

[감사 촬영본](../../../examples/part04/ch01/audit-check-demo.csv)의 A2~D2는 339장 기록에서 가져왔습니다. 이번에는 기록에서 확인한 사실과 팀에서 결정할 내용을 구분합니다.

- E2 **사용자 확인 불가** — 업무명만으로는 신원을 특정할 수 없습니다.
- F2 **다른 팀 전달 보류** — 사내 과제가 포함된 원본에 대한 판단입니다.
- G2 **인증된 사용자·허용 근거·공유 범위 확인** — 담당자가 확인하고 전달 결정을 다시 내립니다.

<a id="review"></a>

## 343장 · 두 전달본 비교

다른 팀에 보낼 요약에는 공개 논문 제목과 링크, 인용 위치를 남깁니다. 담당 팀은 열람 권한을 확인한 뒤 과제 현황과 점수의 계보, 실행 번호를 함께 검토합니다. 사내 자료로 계산한 값은 공유 가능 여부를 따로 확인합니다.

다음 시간에는 [서보 200개를 200팩으로 옮긴 사례](../../part02/ch08/worksheets/score-cases.json#L34-L60)와 [바이오 인용 검토 사례](../../../examples/part03/ch08/review-completed.csv)를 비교합니다.
