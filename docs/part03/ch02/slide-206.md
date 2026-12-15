# 233장 · HER1이 누락된 시작본 검사

[실습 안내](README.md) · [다음 단계](slide-207.md)

제공 프로젝트 `labs/bio-target-agent`를 VS Code로 엽니다. ⌘P에서 `data/exercises/alias_her1/start.yaml`을 찾습니다. aliases에는 EGFR이 있지만 HER1은 없습니다. projects에는 012의 EGFR과 045의 HER1이 있고, expected는 두 과제 모두 EGFR입니다. 이 파일은 그대로 둡니다.

같은 폴더의 터미널에서 다음 명령을 실행합니다.

```bash
uv run python scripts/check_exercise.py alias --start
```

```text
[alias] data/exercises/alias_her1/start.yaml
  연결 결과: {'PRJ-ONC-012': 'EGFR', 'PRJ-ONC-045': None}
FAIL
```

012가 연결됐으므로 검사 자체는 실행됐습니다. 045의 HER1을 어느 표적으로 해석할지 사전에서 찾지 못했습니다. 파일이나 모듈을 찾지 못했다면 실행 위치와 제공 프로젝트 설치 상태부터 확인합니다.
