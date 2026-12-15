# 213~214장 · 한 경로를 읽고 출처별로 세기

[Ch1 전체 순서](README.md) · [원본 03_evidence_path.cypher](../../../examples/part03/ch01/03_evidence_path.cypher) · [Neo4j Browser](http://localhost:7475)

바이오 실습 DB에서 코드 상자 하나씩 순서대로 실행합니다. 각 조회는 읽기 전용입니다.

## 213장 · 비교표의 세 조건을 등록합니다

아래 두 조회에 같은 입력을 씁니다.

```cypher
:params {target: "EGFR", disease: "MONDO_0005233", release: "26.09"}
```

## 213장 · 경로 한 건을 읽습니다

Graph에서 연관 기록의 질환과 근거를 확인합니다. Table에서 같은 근거의 evidence_id와 datasource를 대조합니다. LIMIT 12는 화면에 펼칠 최대 개수입니다. 첫 행은 고정되지 않습니다.

```cypher
MATCH p=(t:Target {symbol:$target})-[:HAS_ASSOCIATION]->(a:Association)-[:SUPPORTED_BY]->(e:Evidence)-[:FROM_SOURCE]->(s:Source)
MATCH (a)-[:FOR_DISEASE]->(d:Disease {mondo_id:$disease})
WHERE a.release=$release
RETURN p,d,e.datasource AS datasource,e.evidence_id AS evidence_id,a.release AS release
LIMIT 12;
```

## 214장 · 같은 조건으로 집계합니다

유형과 출처별로 묶어 각 그룹의 서로 다른 근거를 셉니다. 새 탭이라면 맨 위 입력 조건을 다시 등록합니다.

```cypher
MATCH (t:Target {symbol:$target})-[:HAS_ASSOCIATION]->(a:Association)-[:FOR_DISEASE]->(:Disease {mondo_id:$disease})
MATCH (a)-[:SUPPORTED_BY]->(e:Evidence)-[:HAS_TYPE]->(ty:EvidenceType)
MATCH (e)-[:FROM_SOURCE]->(s:Source)
WHERE a.release=$release
RETURN t.symbol AS symbol,a.evidence_total AS source_total,ty.code AS evidence_type,s.source_id AS source,count(DISTINCT e) AS loaded_evidence
ORDER BY loaded_evidence DESC;
```

## 결과 대조

source_total 30,754는 같은 연관 기록에 반복됩니다. 아래로 합산하지 않습니다. loaded_evidence는 Clinical · clinical_precedence@26.09에서 1,490건, Literature · europepmc@26.09에서 370건입니다. 논문 수나 검색 가능한 초록 수와 단위가 다릅니다.
