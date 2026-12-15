# 248장 · 근거 하나에서 출처와 논문을 따로 확인합니다

[Ch3 실습 순서](README.md)

[바이오 Browser](http://localhost:7475/)에서 아래 상자를 한 번에 하나씩 실행합니다.

### [01_evidence_path.cypher](../../../examples/part03/ch03/01_evidence_path.cypher)

**1. 출처와 유형 조회**

표적과 질환을 고르고, ID가 048e…c098인 근거에서 유형과 출처를 찾습니다. clinical_precedence@26.09, Clinical, 수집일 2026-10-26이 한 행에 나옵니다.

```cypher
MATCH (t:Target {symbol:'EGFR'})-[:HAS_ASSOCIATION]->(a:Association)-[:FOR_DISEASE]->(d:Disease {mondo_id:'MONDO_0005233'})
MATCH (a)-[:SUPPORTED_BY]->(e:Evidence {evidence_id: '048e2957de9143f53700a8f7197d8bf28f0dc098'})
MATCH (e)-[:HAS_TYPE]->(ty:EvidenceType)
MATCH (e)-[:FROM_SOURCE]->(s:Source)
RETURN t.symbol AS target,d.mondo_id AS disease,a.release AS release,e.evidence_id AS evidence,e.score AS score,ty.code AS type,s.source_id AS source,e.retrieved_at AS retrieved_at;
```

### [02_evidence_papers.cypher](../../../examples/part03/ch03/02_evidence_papers.cypher)

**2. 근거 번호만 지정**

같은 근거 번호를 입력값으로 지정합니다. 위의 첫 조회는 이 설정이 필요하지 않습니다.

```cypher
:params {evidence: "048e2957de9143f53700a8f7197d8bf28f0dc098"}
```

**3. 연결 논문과 초록 확인**

논문이 없어도 근거를 남기기 위해 OPTIONAL MATCH를 사용합니다. papers 내부에서 pmid 35343187, has_abstract false, abstract null을 확인합니다. 실습 자료에 초록이 없습니다.

```cypher
MATCH (e:Evidence {evidence_id: $evidence})
OPTIONAL MATCH (e)-[:FROM_SOURCE]->(p:Paper)
OPTIONAL MATCH (e)-[:HAS_TYPE]->(ty:EvidenceType)
RETURN e.evidence_id AS evidence_id, ty.code AS type, e.datasource AS datasource, e.score AS score,
       collect(CASE WHEN p IS NULL THEN null ELSE {pmid: p.pmid, title: p.title, year: p.year, has_abstract: coalesce(p.has_abstract, false),
                abstract: left(p.abstract, 600)} END) AS papers;
```
