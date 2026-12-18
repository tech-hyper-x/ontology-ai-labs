# 287~288장 · MET의 문맥과 교정 범위

VS Code에서 아래 파일을 엽니다. [예문](../../../examples/part03/ch05/context-start.yaml)의 gold는 사람이 정한 기준입니다. S1은 표적명이고 S3과 S4는 조건을 충족했다는 동사입니다. S4에는 대문자 MET 근처에 gene도 있어 규칙이 연결을 잘못 만듭니다.

### ① · 실습 파일

```text
data/exercises/met_context/start.yaml
```

`src/bio_target_agent/foundation/build.py`의 314행에서 `_link_genes`를 찾습니다. 323~327행의 앞뒤 60자와 38행의 MET_CONTEXT에서 gene을 대조합니다.

클로드 코드 오른쪽 터미널에서 `pwd`로 bio-target-agent인지 확인합니다. ①에서 S4만 FAIL이면 의도한 시작 상태입니다. ②는 기존 작업을 덮어쓰지 않습니다. 기존 work.yaml을 보관하고 싶다면 먼저 별도 이름으로 옮긴 뒤 실행합니다. ③은 VS Code에서 work.yaml 맨 아래 overrides 한 줄을 교체하고 저장합니다. ④만 다시 터미널에서 실행합니다.

### ① · 시작본 확인

```bash
uv run python scripts/check_exercise.py met_context --start
```

### ② · 작업본 준비

```bash
cp -n data/exercises/met_context/start.yaml data/exercises/met_context/work.yaml
```

### ③ · 마지막 줄 교체

```yaml
overrides: [{id: S4, remove: MET, reason: "조건 충족을 뜻하는 동사"}]
```

### ④ · 작업본 재검사

```bash
uv run python scripts/check_exercise.py met_context
```

[작업본 예시](../../../examples/part03/ch05/context-completed.yaml)에서 S1·S2·S5는 연결, S3·S4는 연결 안 함입니다. [검사기](../../../examples/part03/reference/labs/bio-target-agent/scripts/check_exercise.py#L62-L76)는 작업 파일을 읽습니다. PASS는 다섯 문장에 대한 결과이며 그래프와 색인은 그대로입니다. [다음 검색 비교](ranking.md)
