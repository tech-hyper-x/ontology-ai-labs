# 바이오 그래프 조회 순서

[Ch2 실습 안내](README.md) · [Neo4j Browser](http://localhost:7475/)

Bolt는 `localhost:7688`입니다. 아래 코드 상자는 한 번에 하나씩 실행합니다. 모든 조회는 준비된 그래프를 읽습니다.

## 229장

**표적 이름과 세 식별자** · [01_identity.cypher](../../../examples/part03/ch02/01_identity.cypher)

첫 MATCH에서 표준 기호 또는 별칭으로 유전자를 찾습니다. Ensembl ID로 표적을 찾고, 연결된 단백질은 OPTIONAL MATCH로 함께 읽습니다.

1. 입력값만 먼저 등록

```cypher
:params {name: "HER1"}
```

2. MATCH부터 RETURN까지 실행

```cypher
MATCH (g:Gene) WHERE g.symbol=$name OR $name IN g.aliases
MATCH (t:Target {ensembl_id:g.ensembl_id})
OPTIONAL MATCH (g)-[:ENCODES]->(p:Protein)-[:ACTS_AS]->(t)
RETURN $name AS original,g.symbol AS symbol,g.ensembl_id AS gene_id,p.uniprot_id AS protein_id,t.target_id AS target_id;
```

Table에서 HER1 → EGFR → ENSG00000146648 → P00533 → TGT:ENSG00000146648 순서로 읽습니다.

## 230장

**질환 기본 키와 교차 참조의 구분** · [05_disease.cypher](../../../examples/part03/ch02/05_disease.cypher)

질환 ID가 조회문 안에 있으므로 추가 입력이 없습니다. xrefs에서 외부 분류의 번호를 읽습니다.

1. MONDO로 질환 조회

```cypher
MATCH (d:Disease {mondo_id:'MONDO_0005233'})
RETURN d.mondo_id AS disease_id,d.name AS name,d.xrefs AS cross_references;
```

한 행의 name은 non-small cell lung carcinoma이고 교차 참조에는 EFO:0003060이 있습니다. 이어서 [대응표](../../../examples/part03/ch02/identifier_mapping-completed.csv)에서 045와 012를 비교한 뒤 [시작본 검사](slide-206.md)로 이동합니다.

## 235장

**두 과제가 가리키는 표적** · [02_projects.cypher](../../../examples/part03/ch02/02_projects.cypher)

작업본 검사와 독립된 조회입니다. 두 과제에서 EGFR로 향하는 경로와 원래 표기를 함께 가져옵니다.

1. 과제와 공통 표적 조회

```cypher
MATCH path=(p:InternalProject)-[r:TARGETS]->(t:Target {symbol:'EGFR'})
RETURN path,p.project_id AS project,p.target_label AS original,r.alias_used AS alias,r.method AS method,t.target_id AS target_id
ORDER BY project;
```

Table에서 PRJ-ONC-012의 EGFR과 PRJ-ONC-045의 HER1을 짚습니다. Graph로 바꾸면 두 화살표가 하나의 TGT:ENSG00000146648로 모입니다.

## 236장

**연결이 보류된 과제** · [03_unresolved.cypher](../../../examples/part03/ch02/03_unresolved.cypher)

WHERE NOT으로 TARGETS 관계가 없는 과제를 찾습니다.

1. 미연결 과제 조회

```cypher
MATCH (p:InternalProject) WHERE NOT (p)-[:TARGETS]->(:Target)
RETURN p.project_id AS project,p.target_label AS original,p.indication AS indication,p.resolved_symbol AS resolved;
```

PRJ-CNS-007 · LRRK2 · 파킨슨병 · null을 확인합니다. 제공 프로젝트의 labs/bio-target-agent에서 다음 명령을 실행합니다.

```bash
python3 ../../examples/part03/ch02/ch02_review.py scope
```

EGFR은 saved_rows와 targets에 모두 있고 LRRK2는 두 곳 모두 없습니다. [대응표](../../../examples/part03/ch02/identifier_mapping-completed.csv)의 마지막 행에 현재 적재 범위 밖으로 보류한 이유가 있습니다.

## 237장

**별칭 해석과 문서 검색 결과의 차이** · [04_search_alias.cypher](../../../examples/part03/ch02/04_search_alias.cypher)

색인 상태를 먼저 확인합니다. 첫 번째 UNWIND는 입력별 청크 수를, 두 번째는 출처별 청크 수를 셉니다. 두 검색 모두 chunk_fulltext를 사용합니다.

1. 색인 상태 확인 · 두 행 모두 ONLINE

```cypher
SHOW INDEXES YIELD name,state WHERE name IN ['chunk_fulltext','chunk_vector'] RETURN name,state;
```

2. 같은 색인에서 이름별 건수 조회

```cypher
UNWIND ['HER1','EGFR'] AS input
CALL db.index.fulltext.queryNodes('chunk_fulltext',input,{limit:1000}) YIELD node,score
RETURN input,count(node) AS chunks,collect(DISTINCT node.source) AS sources
ORDER BY input;
```

3. 출처별로 나누어 조회

```cypher
UNWIND ['HER1','EGFR'] AS input
CALL db.index.fulltext.queryNodes('chunk_fulltext',input,{limit:1000}) YIELD node,score
RETURN input,node.source AS source,count(node) AS chunks ORDER BY input,source;
```

고정 색인의 EGFR 81건은 논문 청크 80건과 사내 청크 1건입니다. HER1은 사내 청크 1건입니다. 두 입력의 검색 건수를 더해 논문 수로 사용하지 않습니다. 238장에서는 과제와 표적의 관계를 다시 보고 Ch3로 넘어갑니다.
