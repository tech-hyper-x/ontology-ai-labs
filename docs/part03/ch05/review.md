# 295장 · 문헌과 문장의 의미 대조

[검토용 주장](../../../examples/part03/reference/labs/bio-target-agent/data/golden/claims.yaml#L32-L36)은 일부러 잘못된 인용을 붙인 CLM-006입니다. 로컬 `data/golden/semantic_review.csv` 마지막 행에는 사전 판정 mismatch가 있지만 pmid와 source_span이 비어 있습니다.

[인용 조회문](../../../examples/part03/ch05/06_review.cypher)의 CITES → FROM_SOURCE를 따라갑니다. ①은 [Neo4j](http://localhost:7475/)에서 실행합니다. ②는 bio-target-agent 터미널에서 시작표를 복사합니다. 기존 work.csv가 있으면 먼저 다른 이름으로 보관합니다. D2의 not_reviewed를 검토한 값으로 바꿉니다. ③은 아래 표대로 편집해 UTF-8 CSV로 저장한 뒤 터미널에서 실행합니다.

### ① · 인용 경로

```cypher
MATCH (c:Claim {claim_id:'CLM-006'})-[:CITES]->(e:Evidence)-[:FROM_SOURCE]->(p:Paper)
RETURN c.target AS target, p.pmid AS pmid, e.evidence_id AS evidence,
       right(p.abstract, 410) AS closing;
```

### ② · 검토표 준비

```bash
cp -n data/exercises/semantic_clm006/start.csv data/exercises/semantic_clm006/work.csv
```

### ③ · 검토표 검사

```bash
uv run python scripts/check_exercise.py semantic
```

[시작표](../../../examples/part03/ch05/review-start.csv)와 [완성 예시](../../../examples/part03/ch05/review-completed.csv)를 대조합니다. 편집 대상은 `data/exercises/semantic_clm006/work.csv`입니다.

| 위치 | 남길 값 |
|---|---|
| A2·B2 | 기존 주장 및 근거 ID 유지. 조회한 근거 ID 전체와 비교 |
| C2 | 38843488 |
| D2 | mismatch |
| E2 | 초록 후반 · treatment-related adverse events |
| F2 | 초록에 보고된 사례가 있어 보고되지 않았다는 주장과 어긋남 |
| G2·H2 | 실제 검토자와 검토일. 예시 이름과 날짜는 교체 |

출력 경로가 work.csv인지 확인합니다. PASS는 판정 라벨과 필수 항목의 형식을 확인한 결과입니다. 인용이 주장을 지지하는지는 사람이 원문과 대조하고, C2의 논문 번호도 직접 확인합니다.
