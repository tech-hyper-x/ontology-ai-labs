# 300장 · 경로와 문장을 따로 검사하기

강의 프로젝트의 `src/bio_target_agent/mcp_server.py` 124~128행에서 확인 범위를 읽습니다. [두 요청](../../../examples/part03/ch06/ch06_call.py#L13-L21)은 [검토용 주장](../../../examples/part03/reference/labs/bio-target-agent/data/golden/claims.yaml)의 번호와 근거 ID를 사용합니다.

### ① · 지난 시간의 인용 경로

```bash
uv run python scripts/ch06_call.py cite
```


```text
도구 check_citation_link
입력 {"claim_id": "CLM-006", "target": "MET", "disease": "NSCLC", "evidence_ids": ["523ed75134e674554acea8f63d0c1032a12f0a1f"]}
release 26.09
linked_target MET · disease MONDO_0005233
exists True · path_ok True
all_ok True
```

CLM-006은 실제 연결도 MET입니다. [Ch5 검토표](../ch05/review.md)에서 사람이 원문과 뜻이 맞지 않는다고 판단했어도 이번 경로 검사는 통과합니다.

### ② · 표적이 어긋난 사례

```bash
uv run python scripts/ch06_call.py mismatch
```


```text
도구 check_citation_link
입력 {"claim_id": "CLM-003", "target": "KRAS", "disease": "NSCLC", "evidence_ids": ["6b359d8538db62b5c253765c417d5b326f04fc5d"]}
release 26.09
linked_target EGFR · disease MONDO_0005233
exists True · path_ok False
all_ok False
```

CLM-003은 주장에 적힌 값이 KRAS, 연결된 값은 EGFR입니다. 근거가 존재하더라도 경로 검사에서 통과하지 못합니다.

[조회문](../../../examples/part03/ch06/citation.cypher) 첫 행은 인용한 근거에서 연관 관계로 이동합니다. 두 주장만 고르고 표적과 질환을 가져옵니다. 세 번째 블록 전체를 [Neo4j Browser](http://localhost:7475/)에서 실행합니다.

### ③ · 두 경로 대조

```cypher
MATCH (c:Claim)-[:CITES]->(e:Evidence)<-[:SUPPORTED_BY]-(a:Association)
WHERE c.claim_id IN ['CLM-003', 'CLM-006']
MATCH (t:Target)-[:HAS_ASSOCIATION]->(a)-[:FOR_DISEASE]->(d:Disease)
RETURN DISTINCT c.claim_id AS claim, c.target AS expected,
       t.symbol AS linked, d.mondo_id AS disease
ORDER BY claim;
```

| claim | expected | linked | disease |
|---|---|---|---|
| CLM-003 | KRAS | EGFR | MONDO_0005233 |
| CLM-006 | MET | MET | MONDO_0005233 |

명령 실행 순서와 달리 조회는 번호순으로 표시됩니다. 이 표는 대상과 질환을 비교하는 보조 조회입니다. 원문 의미는 별도로 검토합니다. [첫 비교표로 돌아가기](compare.md)
