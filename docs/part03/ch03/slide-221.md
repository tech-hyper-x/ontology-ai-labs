# 249장 · 정상 조건과 위반 결과를 구분합니다

[Ch3 실습 순서](README.md)

[바이오 Browser](http://localhost:7475/)에서 아래 상자를 한 번에 하나씩 실행합니다.

### [03_integrity.cypher](../../../examples/part03/ch03/03_integrity.cypher)

**1. 후보 중 근거 없는 연관 수**

후보의 SUPPORTED_BY 연결이 없는 연관만 셉니다. missing_candidate_evidence가 0인 한 행을 반환합니다. 먼저 248장에서 데이터가 조회됐는지 확인합니다.

```cypher
MATCH (a:Association {candidate:true}) WHERE NOT (a)-[:SUPPORTED_BY]->(:Evidence) RETURN count(a) AS missing_candidate_evidence;
```

**2. 출처가 하나가 아닌 근거**

D4에 쓴 규칙을 검사합니다. 도착점이 Source인 선만 셉니다. Paper는 제외합니다. 하나가 아닌 경우만 반환하므로 수업 데이터에서는 결과가 0행입니다.

```cypher
MATCH (e:Evidence) WITH e, COUNT { (e)-[:FROM_SOURCE]->(:Source) } AS source_count WHERE source_count <> 1 RETURN e.evidence_id AS evidence, source_count;
```

**3. 유형이 하나가 아닌 근거**

HAS_TYPE의 도착점이 EvidenceType인 연결을 셉니다. 개수가 하나가 아닌 경우만 남기면 0행입니다. 접속 실패나 구문 오류는 빈 결과로 해석하지 않습니다.

```cypher
MATCH (e:Evidence) WITH e, COUNT { (e)-[:HAS_TYPE]->(:EvidenceType) } AS type_count WHERE type_count <> 1 RETURN e.evidence_id AS evidence, type_count;
```
