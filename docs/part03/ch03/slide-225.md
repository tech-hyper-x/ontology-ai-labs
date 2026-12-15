# 253~255장 · 점수와 건수의 차이

[Ch3 실습 순서](README.md)

[바이오 Browser](http://localhost:7475/)에서 아래 상자를 한 번에 하나씩 실행합니다.

### [05_type_scores.cypher](../../../examples/part03/ch03/05_type_scores.cypher)

**1. 비교할 표적과 질환 지정**

EGFR과 MONDO_0005233을 입력합니다.

```cypher
:params {target: "EGFR", disease: "MONDO_0005233"}
```

**2. 연관 기록에서 유형별 점수만 추출**

score_로 시작하는 속성만 모읍니다. release 26.09, 전체 연관 점수 0.8884, type_scores의 clinical 0.996과 literature 0.9997을 이름으로 확인합니다.

```cypher
MATCH (t:Target)
WHERE t.symbol = $target OR t.target_id = $target OR t.ensembl_id = $target
WITH t
MATCH (t)-[:HAS_ASSOCIATION]->(a:Association)-[:FOR_DISEASE]->(:Disease {mondo_id: $disease})
RETURN t.symbol AS symbol, a.assoc_id AS assoc_id, a.score AS score, a.release AS release,
       [k IN keys(a) WHERE k STARTS WITH 'score_' | {type: substring(k, 6), score: a[k]}] AS type_scores;
```

## 254장

표적과 질환의 연관 점수, 근거 한 건의 점수, 검색 순위용 점수, 사내 기준으로 정한 후보 총점을 구분합니다.

## 255장

[바이오 Browser](http://localhost:7475/)에서 아래 상자를 한 번에 하나씩 실행합니다.

### [06_evidence_groups.cypher](../../../examples/part03/ch03/06_evidence_groups.cypher)

**1. 앞선 표적과 질환을 유지**

같은 대상인지 입력값을 확인합니다.

```cypher
:params {target: "EGFR", disease: "MONDO_0005233"}
```

**2. 전체와 출처별 집계 및 실제 적재 수**

전체 evidence_total 30,754건 중 evidence_counts의 europepmc가 29,222건입니다. 같은 출처에서 실습에 넣은 근거는 europepmc_loaded 370건입니다. groups의 europepmc@26.09에서 loaded 370을 다시 확인합니다. 이는 논문 편수나 초록 수와 다릅니다.

```cypher
MATCH (t:Target)
WHERE t.symbol = $target OR t.target_id = $target OR t.ensembl_id = $target
WITH t
MATCH (t)-[:HAS_ASSOCIATION]->(a:Association)-[:FOR_DISEASE]->(:Disease {mondo_id: $disease})
MATCH (a)-[:SUPPORTED_BY]->(e:Evidence)-[:HAS_TYPE]->(ty:EvidenceType)
MATCH (e)-[:FROM_SOURCE]->(s:Source)
WITH t, a, ty, s, e ORDER BY e.score DESC
WITH t, a, ty, s, count(e) AS loaded, collect(e.evidence_id)[0..3] AS top_evidence
RETURN t.symbol AS symbol, a.evidence_total AS evidence_total, a.evidence_counts AS evidence_counts,
       sum(CASE WHEN s.source_id = 'europepmc@26.09' THEN loaded ELSE 0 END) AS europepmc_loaded,
       collect({type: ty.code, type_name: ty.name, source: s.source_id, loaded: loaded, top_evidence: top_evidence}) AS groups;
```
