# 312장 · 질문을 비교 계획으로 바꾸기

## 한 번의 실행

[바이오 앱](http://localhost:8502/)에서 **표적 비교 → 먼저 검토할 표적 찾기 → 이 질문 선택**을 엽니다. ‘지식 그래프 + 도구’와 EGFR, KRAS, MET을 확인합니다. ‘답변 확인’을 누르면 새 실행이 생깁니다. 수업에서는 `outputs/runs/160814-bbf90b.jsonl` 한 건을 끝까지 봅니다.


### 1. 계획 함수 · VS Code에서 ⌘P 또는 Ctrl+P로 열기

```text
src/bio_target_agent/workflows/target_agent.py:128
```

128행 `plan_node`는 질문의 의도와 후보 이름을 계획에 담습니다. 151행 `resolve_node`에서는 목록의 이름을 차례로 확인합니다. 비교 질문에서 확정하지 못한 대상도 기록합니다.


### 2. 질문과 표적 확인 · 터미널에서 실행

```bash
uv run python scripts/ch07_trace.py plan
```

[ch07_trace.py](../../../examples/part03/ch07/ch07_trace.py)의 `plan` 출력입니다. 맨 왼쪽 숫자는 원본의 줄 번호입니다.

```text
run_id 160814-bbf90b
01 kg_tools 26.09 v1
02 후보 비교 리포트 · compare-targets
04 확정 Target EGFR
06 확정 Target KRAS
08 확정 Target MET
10 EGFR 0.888 · KRAS 0.834 · MET 0.806
```

10행의 연관 점수와 42행의 종합 점수는 다른 항목입니다. 26.09는 자료 버전이고 v1은 평가 기준입니다.

다음은 [후보별 작업](parallel.md)입니다.

[Ch7 실습 목록](README.md)
