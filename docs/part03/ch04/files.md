# 265~266장 · 두 관계에서 같은 근거 찾기

[Ch4 순서](README.md) · [세 후보의 파일 대조표](../../../examples/part03/ch04/path-review.csv)

강의용 프로젝트에서 `data/processed/graph`를 엽니다. 긴 JSON은 줄 바꿈을 켜고 찾기에서 정규식 사용을 끕니다. 아래 값은 EGFR 예시 한 건입니다.

|순서|파일|찾아서 읽을 값|
|---|---|---|
|1|nodes_Association.json|`assoc_id`에서 ENSG00000146648, MONDO_0005233, 26.09 확인|
|2|nodes_Evidence.json|`048e2957`로 찾고 evidence_id의 전체 값을 복사|
|3|rels_SUPPORTED_BY.json|`start`는 연관 번호, `end`는 복사한 근거 번호|
|4|rels_FROM_SOURCE.json|`start`가 같은 근거 번호인 행을 찾고 `end_label`이 Source인 행의 end를 확인|
|5|nodes_Source.json|`source_id`가 `clinical_precedence@26.09`인 노드에서 이름과 릴리스 확인|

**연관 번호**

```text
ENSG00000146648|MONDO_0005233|26.09
```

**근거 번호**

```text
048e2957de9143f53700a8f7197d8bf28f0dc098
```

## 두 관계의 주요 필드

|파일|출발 종류|출발 번호|도착 종류|도착 번호|
|---|---|---|---|---|
|SUPPORTED_BY|Association|ENSG00000146648…|Evidence|048e2957…|
|FROM_SOURCE|Evidence|048e2957…|Source|clinical_precedence@26.09|
|FROM_SOURCE|Evidence|048e2957…|Paper|35343187|

관계 자체의 식별자 `rid`에도 같은 번호가 나옵니다. 꼭 `start`나 `end`에서 읽습니다. [대조표](../../../examples/part03/ch04/path-review.csv)에서 C열과 D열을 한 행씩 비교합니다. KRAS는 3392aa1d…, MET는 052a789a…입니다. 세 행은 전체 데이터에서 고른 예시입니다.

[다음 · 두 노드를 연결하는 코드](load.md)
