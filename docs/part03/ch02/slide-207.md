# 234장 · 작업본에 별칭 한 줄 추가

[시작본 검사](slide-206.md) · [다음 단계의 그래프 조회](graph.md#235장)

1. `labs/bio-target-agent`에서 사본을 만듭니다. 기존 work.yaml이 있으면 별도 이름으로 보관한 뒤 진행합니다. 아래 명령은 기존 파일을 덮어쓰지 않습니다.

```bash
cp -n data/exercises/alias_her1/start.yaml data/exercises/alias_her1/work.yaml
```

2. VS Code에서 ⌘P → `data/exercises/alias_her1/work.yaml`을 엽니다. aliases 아래 EGFR 행 다음에 앞 공백 두 칸을 넣고 `HER1: EGFR` 한 줄만 추가합니다. 아래는 수정한 부분의 모양입니다.

```yaml
aliases:
  EGFR: EGFR
  HER1: EGFR
  ERBB1: EGFR
  c-Met: MET
  MET: MET
```

3. projects와 expected는 유지합니다. ⌘S로 저장하고 이번에는 --start 없이 실행합니다.

```bash
uv run python scripts/check_exercise.py alias
```

```text
[alias] data/exercises/alias_her1/work.yaml
  연결 결과: {'PRJ-ONC-012': 'EGFR', 'PRJ-ONC-045': 'EGFR'}
PASS
```

두 과제의 표준 심볼이 일치합니다. 검사는 작업본만 읽습니다. 235장에서 확인할 연결은 수업 전에 준비된 Neo4j 그래프에 들어 있습니다.
