# 330장 · 도구를 골랐는지와 결과가 맞는지 구분하기


### 1. 별칭과 도구 선택 · VS Code · ⌘P 또는 Ctrl+P

```text
data/golden/evaluation_set.yaml:76
```

- 76~79행 `REL-ALIAS`에서 HER1이 EGFR로 연결되는지 봅니다. 별칭 네 쌍을 묶은 한 문항과 다른 관계 조회 세 문항이 합쳐져 네 건입니다.
- 같은 파일의 127행 `TS-S1`에서 131행 필수 도구, 133행 선후 관계, 134행 호출 횟수를 확인합니다. [발췌본](../../../examples/part03/ch08/criteria.yaml)은 문항 번호로 찾습니다.

| 구분 | 적용하는 기준 |
|---|---|
| 먼저 호출할 도구 | 첫 `score_target`이 첫 `check_citation_link`보다 먼저 나와야 함 |
| 먼저 끝나는 후보 | 병렬 조회에서 후보들의 완료 순서는 채점하지 않음 |
| 호출 횟수 | `score_target`은 1회까지, `get_target_evidence`는 3회까지 |


### 2. 관계와 도구 · 터미널

```bash
uv run python scripts/ch08_review.py tools
```



```text
관계 exact 4/4
REL-ALIAS 별칭 4 개 passed True
도구 tools 7/7
TS-S1 누락 [] · 금지 [] · 순서 [] · 초과 [] passed True
```

네 칸은 필수 도구 누락, 금지된 도구 사용, 선후 관계 위반, 호출 횟수 초과를 순서대로 보여 줍니다. TS-S1은 132행의 금지 목록이 비어 있습니다. 금지 칸이 비어 있어도 호출이 모두 필요했다는 뜻으로 해석할 수는 없습니다. 올바른 도구를 불렀어도 문장에 잘못된 대상의 근거를 붙일 수 있습니다.

다음은 [인용 경로](paths.md)입니다.

[Ch8 실습 순서](README.md)
