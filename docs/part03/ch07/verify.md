# 324장 · 작업본 검사

9행까지 수정한 사본을 저장하고 같은 폴더에서 실행합니다. `--start`를 빼고 첫 줄이 `work.yaml`인지 확인합니다. 작업본이 없으면 검사기가 시작본을 읽습니다.


### 1. 작업본 검사 · 터미널에서 실행

```bash
uv run python scripts/check_exercise.py report_review
```



```text
[report_review] data/exercises/report_review/work.yaml
  R1 [verified] MET 총점은 0.8739로 가장 높습니다.
  R2 [verified] EGFR 점수는 0.7356입니다.
  R3 [verified] KRAS 는 안전성 기록이 없어 근거 공백이 있습니다.
  검토 상태: passed · 확인 3
PASS
```

[시작본 검사](inspect.md)와 비교합니다. 확인 3은 후보 설명 세 줄의 개수입니다. 결론은 별도로 확인합니다. 통과한 경우에도 KRAS의 안전성 기록이 비어 있다는 설명을 총점만으로 뒷받침할 수는 없습니다. [Ch6 검산표](../../../examples/part03/ch06/score-check.csv)에서 합계 0.7670과 안전성 행의 근거 칸을 확인합니다.

다음은 [실제 실행의 검토 과정](review.md)입니다.

[Ch7 실습 목록](README.md)
