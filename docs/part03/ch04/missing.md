# 274~275장 · 출처가 비어 있는 근거를 남기기

[Ch4 순서](README.md) · [교정 전 시작본](../../../examples/part03/ch04/start.json)

## 274장 · 같은 세 행으로 비교

[첫 조회](../../../examples/part03/ch04/03_match.cypher)와 [두 번째 조회](../../../examples/part03/ch04/04_optional.cypher)는 시작 파일의 연결을 임시 목록으로 재현합니다. 둘째 근거의 link가 null입니다. UNWIND로 세 행을 만들고 이미 있는 Source 노드와 번호를 맞춥니다. DB 안에 예제 근거를 만들지 않습니다.

① 완성된 경로만 남깁니다.

```cypher
UNWIND [
  {id:'ev_demo_1', link:'cancer_gene_census@26.09'},
  {id:'ev_demo_2', link:null},
  {id:'ev_demo_3', link:'cancer_gene_census@26.09'}
] AS row
MATCH (s:Source {source_id:row.link})
RETURN row.id AS evidence, s.source_id AS source
ORDER BY evidence;
```

② 출처가 없어도 기준 근거를 남깁니다.

```cypher
UNWIND [
  {id:'ev_demo_1', link:'cancer_gene_census@26.09'},
  {id:'ev_demo_2', link:null},
  {id:'ev_demo_3', link:'cancer_gene_census@26.09'}
] AS row
OPTIONAL MATCH (s:Source {source_id:row.link})
RETURN row.id AS evidence, s.source_id AS source
ORDER BY evidence;
```

|방식|반환 행|ev_demo_2|
|---|---:|---|
|MATCH|2|결과에서 빠짐|
|OPTIONAL MATCH|3|번호는 유지, 출처가 null|

## 275장 · 실습 DB의 모든 근거 검사

[Ch3 무결성 검사 파일](../../../examples/part03/ch03/03_integrity.cypher)의 가운데 조회문입니다. 먼저 Evidence를 모두 잡고 근거 하나에서 Source로 가는 관계만 셉니다. 하나와 다르면 근거 번호와 개수를 반환합니다.

① 실제 그래프 · 무결성 검사 03의 두 번째 조회만 실행합니다.

```cypher
MATCH (e:Evidence) WITH e, COUNT { (e)-[:FROM_SOURCE]->(:Source) } AS source_count WHERE source_count <> 1 RETURN e.evidence_id AS evidence, source_count;
```

수업용 DB에서는 2,921건 중 위반 0행입니다. 위 예제의 세 건과 구분합니다. 다음 단계에서는 [결과 기록](../../../examples/part03/ch04/result-completed.csv)의 초록 유무를 보고 검색할 문서를 고릅니다.
