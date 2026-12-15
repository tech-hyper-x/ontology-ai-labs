# 295장 · 첫 호출의 결과를 다음 입력에 사용

[11행](../../../examples/part03/ch06/ch06_call.py#L10-L12)에서 target이 앞선 결과인 EGFR인지 확인합니다. 예제는 두 요청을 독립적으로 실행하므로 입력값을 미리 정해 두었습니다. disease는 처음 질문에서 가져온 NSCLC입니다.

### ① · 표적 한 개의 근거

```bash
uv run python scripts/ch06_call.py evidence
```


```text
도구 get_target_evidence
입력 {"target": "EGFR", "disease": "NSCLC"}
release 26.09
symbol EGFR · assoc_id ENSG00000146648|MONDO_0005233|26.09
assoc_score 0.8884
대표 근거 ID 0559257ab9d5590a8e2bf8414d41133591f9d3ca
```

[작성표](../../../examples/part03/ch06/calls-start.csv)의 B3에는 B2를 복사합니다. C3에는 `get_target_evidence`, D3에는 `target=EGFR / disease=NSCLC`를 씁니다. E3에는 이번 응답의 대표 근거 ID 전체를 복사하고 F3에는 `MONDO_0005233 / 26.09`를 적습니다.

`assoc_id`는 표적과 질환, 자료 버전을 묶은 값입니다. 근거 한 건의 ID와 구분합니다. [완성표](../../../examples/part03/ch06/calls-completed.csv)의 예시와 비교한 뒤 4행과 5행을 다음 실습에서 실행합니다. [계산 조건](policy.md)
