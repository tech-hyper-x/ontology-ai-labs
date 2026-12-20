# 329장 · 상위 다섯 편을 직접 채점하기


### 1. 저장된 결과 세 번째 줄 · VS Code · ⌘P 또는 Ctrl+P

```text
outputs/eval/20261031-160101-fixed_llm/results.csv:3
```

머리글을 포함한 3행에서 `R-G12C`, `hybrid→hybrid`, `recall@5`, `0.5`, `True`를 봅니다. [저장 결과 발췌](../../../examples/part03/ch08/results-sample.csv)에서도 같은 행을 볼 수 있습니다.

[기준 목록](../../../examples/part03/ch08/criteria.yaml)의 `R-G12C`를 왼쪽에 놓고 오른쪽에는 [편집용 시작표](../../../examples/part03/ch08/search-start.csv)를 엽니다. B열의 논문 번호를 한 줄씩 확인합니다.

| 셀 | 입력 | 이유 |
|---|---|---|
| C2 | 1 | 34759319가 relevant에 있음 |
| C3 | 0 | 34471232는 partial |
| C4 | 1 | 39215000이 relevant에 있음 |
| C5 | 0 | 39047616은 partial |
| C6 | 1 | 33824136이 relevant에 있음 |
| C7 | `=SUM(C2:C6)` | 찾은 관련 논문 3편 |
| C8 | `=C7/6` | 미리 고른 관련 논문 6편 중 3편 |

[완성표](../../../examples/part03/ch08/search-completed.csv)를 엽니다. 3/5는 반환된 다섯 편 중 직접 관련된 비율입니다. 여기서 구하는 재현율은 3/6입니다. ‘한 편 이상 찾음’은 첫 결과에서 이미 충족했습니다.


### 2. 문헌 번호 대조 · 터미널

```bash
uv run python scripts/ch08_review.py search
```



```text
hybrid R-G12C
1 34759319 relevant
2 34471232 partial
3 39215000 relevant
4 39047616 partial
5 33824136 relevant
Recall@5 3/6 = 0.50   passed=True
bm25 R-G12C
1 34471232 partial
2 39047616 partial
3 39215000 relevant
4 34759319 relevant
5 37683526 not_relevant
Recall@5 2/6 = 0.33   passed=True
```

키워드 검색도 상위 다섯 편을 보면 통과하지만 첫 결과는 일부 관련입니다. 같은 질문의 두 방식을 첫 번째 결과와 다섯 번째 결과까지 나눠서 봅니다.

다음은 [관계와 도구 선택](tools.md)입니다.

[Ch8 실습 순서](README.md)
