# 268장 · 적재 로그에서 확인할 값과 현재 DB 검사

[Ch4 순서](README.md) · [조회문 파일](../../../examples/part03/ch04/05_counts.cypher)

## 입력 파일

강의 프로젝트의 `data/processed/graph`에서 직접 센 값입니다. [적재 스크립트](../../../examples/part03/reference/labs/bio-target-agent/scripts/load_graph.py#L19-L24) 20행이 출력하는 건수는 파일에 담긴 행 수입니다. 기존 DB를 유지하므로 적재를 새로 실행하지 않습니다.

|파일|입력 행|나누어 읽는 기준|
|---|---:|---|
|nodes_Evidence.json|2,921|근거 노드|
|rels_FROM_SOURCE.json|5,740|도착점 Source 2,921행, Paper 2,819행|

첫 조회는 근거마다 Source와 Paper로 가는 관계를 세고 각각 합칩니다. 한 건에 두 곳, 다른 건에 0곳이 연결돼도 합계는 같을 수 있어 두 번째 단계에서 근거마다 검사합니다.

① Neo4j Browser에서 근거와 두 종류의 연결을 셉니다.

```cypher
MATCH (e:Evidence)
RETURN count(e) AS evidence,
       sum(COUNT { (e)-[:FROM_SOURCE]->(:Source) }) AS to_source,
       sum(COUNT { (e)-[:FROM_SOURCE]->(:Paper) }) AS to_paper;
```

② 강의용 bio-target-agent 터미널에서 검사만 실행합니다.

```bash
uv run python -c "from bio_target_agent.graph.client import make_driver; from bio_target_agent.ontology import run_validation; d=make_driver(); r=run_validation(d); d.close(); print('checks',len(r),'violations',sum(x['violations'] for x in r)); print(*[(x['name'],x['violations']) for x in r if x['name']=='cardinality:Evidence.Source'])"
```

## 수업용 결과

|evidence|to_source|to_paper|
|---:|---:|---:|
|2921|2921|2819|

```text
checks 41 violations 0
('cardinality:Evidence.Source', 0)
```

검사 41개에서 위반이 없습니다. 아래 0은 출처가 정확히 하나라는 조건을 어긴 건수입니다. 이 검사만으로 인용한 문장의 의미까지 판단할 수는 없습니다.

[다음 · 세 건짜리 작업 파일에서 누락 교정](repair.md)
