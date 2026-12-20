# 331장 · 연결이 없는 행까지 남기기

[주장 원본](../../../examples/part03/reference/labs/bio-target-agent/data/golden/claims.yaml)에서 세 주장과 근거 번호를 확인합니다. [기대 판정](../../../examples/part03/ch08/criteria.yaml)에서 `CIT-003`은 `CLM-003`을 검사하는 문항입니다.

[조회문 파일](../../../examples/part03/ch08/check-paths.cypher)을 열고 실행 전에 아래 내용을 짚습니다.

- `UNWIND`가 세 입력을 한 줄씩 넘깁니다.
- `OPTIONAL MATCH`는 인용을 찾지 못한 경우에도 입력을 유지합니다. 그래프만으로 원래 번호가 틀렸는지, 적재 중 빠졌는지 구분할 수 없어 원본을 먼저 확인합니다.
- `cited`는 근거 연결 유무입니다. `expected`는 원본에서 옮긴 이름, `linked`는 연결에서 찾은 이름입니다. 질환까지 대조합니다.

[바이오 브라우저](http://localhost:7475/)에서 아래 전체를 한 번에 실행하고 Table을 엽니다.


### 1. 세 주장의 연결 · Neo4j Browser · 전체 실행

```cypher
UNWIND [
  {id:'CLM-003', expected:'KRAS'},
  {id:'CLM-004', expected:'EGFR'},
  {id:'CLM-006', expected:'MET'}
] AS item
OPTIONAL MATCH (c:Claim {claim_id:item.id})-[:CITES]->(e:Evidence)
OPTIONAL MATCH (t:Target)-[:HAS_ASSOCIATION]->(a:Association)-[:SUPPORTED_BY]->(e)
OPTIONAL MATCH (a)-[:FOR_DISEASE]->(d:Disease)
RETURN DISTINCT item.id AS claim, item.expected AS expected,
       e IS NOT NULL AS cited, t.symbol AS linked, d.mondo_id AS disease
ORDER BY claim;
```

| claim | expected | cited | linked | disease |
|---|---|---|---|---|
| CLM-003 | KRAS | true | EGFR | MONDO_0005233 |
| CLM-004 | EGFR | false | null | null |
| CLM-006 | MET | true | MET | MONDO_0005233 |


### 2. 실제 경로와 기대 판정 · 터미널

```bash
uv run python scripts/ch08_review.py paths
```



```text
문항      주장      기대경로  실제경로  판정일치   오류
CIT-001 CLM-001 True      True      True      —
CIT-002 CLM-002 True      True      True      —
CIT-003 CLM-003 False     False     True      wrong_target
CIT-004 CLM-004 False     False     True      missing_id
CIT-005 CLM-005 True      True      True      —
CIT-006 CLM-006 True      True      True      —
기대 판정 일치 6/6
```

CIT-003과 CIT-004는 경로가 틀리도록 만든 문항입니다. 기대경로와 실제경로가 모두 False여서 판정일치는 True입니다. 두 문항의 오류 원인은 각각 다른 표적과 없는 근거 번호입니다. 006은 대상과 질환이 맞지만 의미는 따로 검토합니다.

다음은 [검토표 사본 작성](review.md)입니다.

[Ch8 실습 순서](README.md)
