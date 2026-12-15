# 250장 · 인용 경로와 입력 파일을 대조합니다

[Ch3 실습 순서](README.md)

[바이오 Browser](http://localhost:7475/)에서 아래 상자를 한 번에 하나씩 실행합니다.

### [04_claim_paths.cypher](../../../examples/part03/ch03/04_claim_paths.cypher)

**1. 인용한 근거에서 표적과 질환으로 이동**

[claims.yaml](../../../examples/part03/reference/labs/bio-target-agent/data/golden/claims.yaml)의 입력은 6개입니다. Claim에서 CITES로 간 뒤 SUPPORTED_BY를 역방향으로 확인합니다. 결과는 001·002·003·005·006 다섯 행입니다. CLM-003의 expected는 KRAS, links의 target은 EGFR입니다.

```cypher
MATCH (c:Claim)
OPTIONAL MATCH (c)-[:CITES]->(e:Evidence)<-[:SUPPORTED_BY]-(a:Association)<-[:HAS_ASSOCIATION]-(t:Target)
OPTIONAL MATCH (a)-[:FOR_DISEASE]->(d:Disease)
RETURN c.claim_id AS claim,c.target AS expected,c.text AS text,c.label AS example_label,
collect(DISTINCT {evidence:e.evidence_id,target:t.symbol,disease:d.mondo_id}) AS links ORDER BY claim;
```

**2. 목록에서 빠진 근거 번호 직접 확인**

원본 CLM-004의 인용 번호 ev_does_not_exist_0001로 직접 조회합니다. evidence_exists가 false입니다. 존재하는 인용 근거가 하나도 없는 이 예시는 적재된 Claim 목록에 없습니다.

```cypher
OPTIONAL MATCH (e:Evidence {evidence_id:'ev_does_not_exist_0001'})
RETURN e IS NOT NULL AS evidence_exists;
```

## 260장

[평가용 문장](../../../examples/part03/reference/labs/bio-target-agent/data/golden/claims.yaml) 32~36행과 위 첫 조회의 CLM-006을 비교합니다. expected와 links의 표적은 둘 다 MET입니다. example_label은 사람이 붙인 평가값입니다. 경로가 있어도 보고가 없었다는 포괄적인 문장을 뒷받침할 조사 범위나 기간을 이 연결만으로 알 수 없습니다.
