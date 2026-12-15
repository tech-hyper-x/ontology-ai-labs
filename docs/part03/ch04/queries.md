# 270~273장 · 출처와 문헌을 따로 조회하기

[Ch4 순서](README.md) · [시작표](../../../examples/part03/ch04/result-start.csv) · [완성표](../../../examples/part03/ch04/result-completed.csv)

[바이오 Browser](http://localhost:7475/)에서 아래 상자를 **각각** 실행합니다. 01은 표적, 질환, 근거 번호가 본문에 있습니다. 릴리스는 결과에서 읽습니다. 02는 근거 번호만 등록한 뒤 본문을 실행합니다. 표적을 바꿀 때 이 번호를 다시 등록합니다.

## 272장 · EGFR

[01 출처](../../../examples/part03/ch03/01_evidence_path.cypher) · [02 문헌](../../../examples/part03/ch03/02_evidence_papers.cypher)

01은 표적과 질환 사이의 연관에서 근거를 찾고 출처로 이어지는 경로를 반환합니다. 02는 같은 근거에서 논문이 없을 때도 근거 행을 남깁니다. 논문이 있으면 papers 안에 PMID와 초록 유무가 표시됩니다.

① 출처 조회 · 별도 입력 등록 없이 전체 실행

```cypher
MATCH (t:Target {symbol:'EGFR'})-[:HAS_ASSOCIATION]->(a:Association)-[:FOR_DISEASE]->(d:Disease {mondo_id:'MONDO_0005233'})
MATCH (a)-[:SUPPORTED_BY]->(e:Evidence {evidence_id: '048e2957de9143f53700a8f7197d8bf28f0dc098'})
MATCH (e)-[:HAS_TYPE]->(ty:EvidenceType)
MATCH (e)-[:FROM_SOURCE]->(s:Source)
RETURN t.symbol AS target,d.mondo_id AS disease,a.release AS release,e.evidence_id AS evidence,e.score AS score,ty.code AS type,s.source_id AS source,e.retrieved_at AS retrieved_at;
```

② 논문 조회 준비 · 입력 등록 한 줄만 실행

```text
:params {evidence: "048e2957de9143f53700a8f7197d8bf28f0dc098"}
```

③ 같은 Browser에서 논문 조회 본문 전체 실행

```cypher
MATCH (e:Evidence {evidence_id: $evidence})
OPTIONAL MATCH (e)-[:FROM_SOURCE]->(p:Paper)
OPTIONAL MATCH (e)-[:HAS_TYPE]->(ty:EvidenceType)
RETURN e.evidence_id AS evidence_id, ty.code AS type, e.datasource AS datasource, e.score AS score,
       collect(CASE WHEN p IS NULL THEN null ELSE {pmid: p.pmid, title: p.title, year: p.year, has_abstract: coalesce(p.has_abstract, false),
                abstract: left(p.abstract, 600)} END) AS papers;
```

## 273장 · KRAS

[01 출처](../../../examples/part03/ch04/01_kras.cypher) · [02 문헌](../../../examples/part03/ch04/02_kras.cypher)

표적과 근거를 바꾸고 질환은 유지합니다. ②를 건너뛰면 ③에서 EGFR 번호를 다시 쓰게 됩니다.

① 출처 조회 · 별도 입력 등록 없이 전체 실행

```cypher
MATCH (t:Target {symbol:'KRAS'})-[:HAS_ASSOCIATION]->(a:Association)-[:FOR_DISEASE]->(d:Disease {mondo_id:'MONDO_0005233'})
MATCH (a)-[:SUPPORTED_BY]->(e:Evidence {evidence_id: '3392aa1d2d686d77dab579c785629b80a9f370b1'})
MATCH (e)-[:HAS_TYPE]->(ty:EvidenceType)
MATCH (e)-[:FROM_SOURCE]->(s:Source)
RETURN t.symbol AS target,d.mondo_id AS disease,a.release AS release,e.evidence_id AS evidence,e.score AS score,ty.code AS type,s.source_id AS source,e.retrieved_at AS retrieved_at;
```

② 논문 조회 준비 · 입력 등록 한 줄만 실행

```text
:params {evidence: "3392aa1d2d686d77dab579c785629b80a9f370b1"}
```

③ 같은 Browser에서 논문 조회 본문 전체 실행

```cypher
MATCH (e:Evidence {evidence_id: $evidence})
OPTIONAL MATCH (e)-[:FROM_SOURCE]->(p:Paper)
OPTIONAL MATCH (e)-[:HAS_TYPE]->(ty:EvidenceType)
RETURN e.evidence_id AS evidence_id, ty.code AS type, e.datasource AS datasource, e.score AS score,
       collect(CASE WHEN p IS NULL THEN null ELSE {pmid: p.pmid, title: p.title, year: p.year, has_abstract: coalesce(p.has_abstract, false),
                abstract: left(p.abstract, 600)} END) AS papers;
```

## 편집본에 남길 값

|행|C · source|D · pmid|E · has_abstract|F · 확인 범위|
|---|---|---|---|---|
|2 EGFR|clinical_precedence@26.09|35343187|false|번호 확인 · 원문 확인 필요|
|3 KRAS|europepmc@26.09|34471232|true|저장한 초록 확인 가능|

초록 유무는 저장본 기준입니다. 화면에는 초록의 앞 600자까지만 반환합니다. [다음 · 연결 누락을 결과에 남기기](missing.md)
