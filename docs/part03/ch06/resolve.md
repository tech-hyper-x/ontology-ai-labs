# 294장 · 이름을 확인하고 호출표 2행 작성

[예제 파일](../../../examples/part03/ch06/ch06_call.py#L9-L12) 10행의 resolve와 26~27행의 Client, call_tool을 짚습니다. 입력은 파일에 미리 적어 뒀고 출력은 실제 도구 응답에서 꺼냅니다.

터미널에서 `pwd`로 위치를 확인하고 `ls scripts/ch06_call.py`를 실행합니다. 파일이 없다면 [준비 절차](README.md)를 따라 강의용 프로젝트의 scripts에 넣습니다.

### ① · 별칭 확인

```bash
uv run python scripts/ch06_call.py resolve
```


```text
도구 resolve_entity
입력 {"name": "HER1", "kind": "Target"}
release 26.09
query HER1 · matched alias
resolved.id EGFR · ambiguous False
```

| [시작표](../../../examples/part03/ch06/calls-start.csv) | 입력할 값 | 읽을 곳 |
|---|---|---|
| B2 | 실습 MCP | 이번 연결 방식 |
| C2 | resolve_entity | 첫 줄 |
| D2 | name=HER1 / kind=Target | 입력 |
| E2 | EGFR | resolved.id |
| F2 | alias / ambiguous=False | matched와 모호성 |

여기서 반환된 EGFR은 다음 도구가 받는 표적 이름입니다. 연관 관계에 쓰이는 더 긴 식별자는 [다음 결과](calls.md)에서 확인합니다.
