# 306장 · 실행과 호출 구분

`run_id`는 질문 한 번, `event_id`는 기록 한 줄, `call_id`는 도구 한 번에 해당합니다. 긴 줄은 ⌥Z로 접어 봅니다.


### 1. 저장한 실행 · VS Code에서 ⌘P 또는 Ctrl+P로 열기

```text
outputs/runs/160814-bbf90b.jsonl:14
```

1행에서 실행 번호를 확인합니다. 14~16행은 같은 근거 도구의 세 요청입니다. 17행에는 KRAS의 결과가 먼저 도착합니다. 18행과 20행은 해당 후보의 다음 조회인 `get_compounds`입니다.

### 2. 같은 도구의 시작과 완료 · 터미널에서 실행

```bash
uv run python scripts/ch07_trace.py calls
```



```text
run_id 160814-bbf90b
14 tool_started d9257696 EGFR
15 tool_started 9e6d8fc9 KRAS
16 tool_started afa010a1 MET
17 tool_finished 9e6d8fc9 KRAS
19 tool_finished afa010a1 MET
21 tool_finished d9257696 EGFR
```

근거 도구만 남겨서 18·20행은 보이지 않습니다. 원본 줄 번호는 유지합니다. 새로 실행하면 완료 순서와 호출 번호가 달라질 수 있습니다.

다음은 [시작과 완료를 연결하는 표](pairs.md)입니다.

[Ch7 실습 목록](README.md)
