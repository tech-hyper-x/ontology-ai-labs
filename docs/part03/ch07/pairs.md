# 307장 · 호출 번호로 연결하기

[시작표](../../../examples/part03/ch07/calls-start.csv)를 편집기로 엽니다. A~C열에는 [실행 기록](run.md)의 14~16행을 옮겨 두었습니다. C2의 `d9257696`을 완료 목록에서 찾아 D2에 `21`을 적습니다.


### 1. 호출 번호로 짝짓기 · 터미널에서 실행

```bash
uv run python scripts/ch07_trace.py pairs
```



```text
run_id 160814-bbf90b
9e6d8fc9   15 → 17   KRAS 연관 0.8338 · 근거 6,300건 · 대표 12건
afa010a1   16 → 19   MET 연관 0.8057 · 근거 3,636건 · 대표 14건
d9257696   14 → 21   EGFR 연관 0.8884 · 근거 30,754건 · 대표 18건
```

| 대상 | D 완료 행 | E 질환 연관 점수 | F 대표 근거 수 |
|---|---:|---:|---:|
| 2행 EGFR | 21 | 0.8884 | 18 |
| 3행 KRAS | 17 | 0.8338 | 12 |
| 4행 MET | 19 | 0.8057 | 14 |

[완성표](../../../examples/part03/ch07/calls-completed.csv)와 비교합니다. EGFR의 전체 30,754건과 대표 18건을 구분합니다. `target_agent.py` 269~279행에서 원래 후보 순서로 카드를 정렬하고 후보 목록, 질환, 평가 정책으로 총점을 요청합니다.


### 2. 점수 요청과 반환 · 터미널에서 실행

```bash
uv run python scripts/ch07_trace.py score
```



```text
run_id 160814-bbf90b
41 7f6e3c73 score_target {'targets': ['EGFR', 'KRAS', 'MET'], 'disease': 'NSCLC', 'policy': 'v1'}
42 7f6e3c73 MET 0.8739 · KRAS 0.767 · EGFR 0.7356
43 리포트 작성
```

가장 먼저 완료된 후보는 KRAS, 연관 점수가 가장 높은 후보는 EGFR, 정책 총점 1위는 MET입니다. [Ch6 검산표](../../../examples/part03/ch06/score-check.csv)를 열어 합계가 여러 항목의 가중 점수에서 나오는지 확인합니다.

다음은 [조회 상태](states.md)입니다.

[Ch7 실습 목록](README.md)
