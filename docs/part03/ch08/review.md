# 332장 · 문장과 원문이 어긋나는 경우

[주장 원본](../../../examples/part03/reference/labs/bio-target-agent/data/golden/claims.yaml)에서 CLM-006에 포함된 ‘보고되지 않았다’는 표현을 봅니다. [조회문](../../../examples/part03/ch08/paper.cypher)은 주장 → 근거 → 논문을 따라가고 `right`로 초록 끝부분을 가져옵니다.


### 1. 인용한 초록 확인 · Neo4j Browser · 전체 실행

```cypher
// 인용한 근거가 연결된 논문과 저장된 초록 끝부분
MATCH (c:Claim {claim_id:'CLM-006'})-[:CITES]->(e:Evidence)-[:FROM_SOURCE]->(p:Paper)
RETURN c.target AS target, p.pmid AS pmid, e.evidence_id AS evidence,
       right(p.abstract, 410) AS closing;
```

[바이오 브라우저](http://localhost:7475/)의 Table에서 논문 번호 38843488을 확인합니다. `closing`에서 `treatment-related adverse events`가 들어 있는 문장을 읽고 주장의 표현과 대조합니다. 인용한 구절이 그 주장을 뒷받침하는지에 한정해 판단합니다.


### 2. 사람 검토 기록 · VS Code · ⌘P 또는 Ctrl+P

```text
data/golden/semantic_review.csv:8
```

기준표에는 CLM-005의 근거가 둘이라 여섯 주장에 일곱 행이 있습니다. 마지막 줄의 `mismatch`는 강사의 사전 판정입니다. `source_span`은 원래 비어 있습니다. [검토 상태 발췌](../../../examples/part03/ch08/review-status.csv)는 수정하지 않습니다.


### 3. 시작본 확인 · 터미널

```bash
uv run python scripts/check_exercise.py semantic --start
```

연습 파일은 비어 있어 FAIL이 정상입니다. 판정, 원문 구간, 이유, 작성자와 작성일이 빠진 것을 확인합니다. 검사기 맨 아래의 일반 복사 명령은 실행하지 않습니다. VS Code 탐색기에서 `data/exercises/semantic_clm006/work.csv`가 있으면 먼저 이름을 바꿔 보관합니다. 예를 들어 `work-before-ch8.csv`를 쓰고, 같은 이름이 있으면 새 이름을 정합니다.


### 4. 작업본 복사 · 터미널

```bash
cp -n data/exercises/semantic_clm006/start.csv data/exercises/semantic_clm006/work.csv
cmp data/exercises/semantic_clm006/start.csv data/exercises/semantic_clm006/work.csv
```

`cp -n`은 기존 파일을 덮어쓰지 않습니다. `cmp`의 출력이 없으면 사본과 시작본이 같습니다. 차이가 표시되면 작업본을 보관한 뒤 이 단계를 반복합니다.



### 5. 작업본 두 번째 줄 · VS Code · ⌘P 또는 Ctrl+P

```text
data/exercises/semantic_clm006/work.csv:2
```

[시작표](../../../examples/part03/ch08/review-start.csv)의 머리글은 그대로 두고 두 번째 줄만 선택합니다. 둘째 줄 앞의 CLM-006과 미검토 표시 `not_reviewed`를 확인한 뒤 아래 예시로 교체합니다.


### 6. 두 번째 줄 전체 교체 · 두 번째 행만 교체

```text
CLM-006,523ed75134e674554acea8f63d0c1032a12f0a1f,38843488,mismatch,초록 후반 · treatment-related adverse events,초록에 보고된 사례가 있어 보고되지 않았다는 주장과 어긋남,실습 예시,2026-12-15
```

위 행은 수업 예시입니다. 본인이 판정한 기록을 남길 때는 직접 읽은 구절과 판단 이유, 실제 작성자와 날짜를 씁니다. 저장한 사본을 [완성 예시](../../../examples/part03/ch08/review-completed.csv)와 대조합니다.


### 7. 사본 형식 검사 · 터미널

```bash
uv run python scripts/check_exercise.py semantic
```



```text
[semantic] data/exercises/semantic_clm006/work.csv
PASS
```

[검사 함수](../../../examples/part03/reference/labs/bio-target-agent/scripts/check_exercise.py#L103-L114)의 `check_semantic`에서 109행은 허용된 판정값을, 111~113행은 원문 구절·이유·작성자·날짜를 확인합니다. 문장과 구절이 맞는지는 사람이 읽어야 합니다.

| 문제 | 조치와 재확인 |
|---|---|
| 검색에서 근거를 놓침 | 검색어를 조정하고 같은 기준 목록으로 다시 계산 |
| 다른 후보의 근거 연결 | 근거 번호를 수정하고 대상과 질환을 다시 조회 |
| 없는 근거 | 원본 번호와 적재 상태를 확인하고 연결 재조회 |
| 문장과 원문 불일치 | 주장을 보류하고 문장을 고친 뒤 원문과 재대조 |

다음은 [Part 3 정리](summary.md)입니다.

[Ch8 실습 순서](README.md)
