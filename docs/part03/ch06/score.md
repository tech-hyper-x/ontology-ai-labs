# 307장 · 한 후보의 다섯 항목 검산

[307장 검산표 바로 열기](https://tech-hyper-x.github.io/ontology-ai-labs/kras.html) · [HTML 원본](../../../examples/part03/ch06/kras.html)

1. **첫 행 계산 → 나머지 행 계산 → 합계 계산** 순서로 누릅니다. 각 행을 소수 넷째 자리까지 반올림해 더하면 KRAS 총점은 0.7670입니다.
2. **0점으로 가정**을 누릅니다. 기록 건수 0을 B4의 점수로 잘못 입력하면 합계가 0.6920으로 바뀝니다. 이 변경은 검산표에만 적용됩니다.
3. **정책값 복원**을 눌러 B4가 0.5, 합계가 0.7670으로 돌아왔는지 확인한 뒤 아래 도구 출력과 대조합니다.

[호출 예제](../../../examples/part03/ch06/ch06_call.py#L12)의 세 표적과 정책을 확인합니다. 앱을 실행한 터미널은 그대로 두고 두 번째 터미널을 사용합니다.

### ① · 정책 점수 대조

```bash
uv run python scripts/ch06_call.py score
```


```text
도구 score_target
입력 {"targets": ["EGFR", "KRAS", "MET"], "disease": "NSCLC", "policy": "v1"}
release 26.09
policy prioritization_policy_v1
MET rank 1 · total 0.8739
KRAS rank 2 · total 0.7670
EGFR rank 3 · total 0.7356
genetic        0.9233 × 0.30 → 0.2770
tractability   1.0000 × 0.25 → 0.2500
safety         0.5000 × 0.15 → 0.0750
novelty        0.8000 × 0.15 → 0.1200
internal_fit   0.3000 × 0.15 → 0.0450
gaps ['안전성 이슈 기록 없음']
```

[검산표](../../../examples/part03/ch06/score-check.csv)에서 KRAS의 가중 점수 열을 위에서 아래로 더합니다. 0.2770 + 0.2500 + 0.0750 + 0.1200 + 0.0450 = 0.7670입니다. 출력 맨 아래의 자료 공백도 확인합니다.

직접 계산할 때는 [연습용 표](../../../examples/part03/ch06/score-start.csv)의 D2에 `=ROUND(B2*C2,4)`를 입력하고 D6까지 채웁니다. D7에는 `=SUM(D2:D6)`를 입력합니다. [인용 경로 대조](citation.md)
