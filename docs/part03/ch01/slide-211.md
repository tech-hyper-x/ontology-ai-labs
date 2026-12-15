# 211장 · 과제 표기 HER1으로 EGFR 찾기

[Ch1 전체 순서](README.md) · [원본 02_alias.cypher](../../../examples/part03/ch01/02_alias.cypher) · [Neo4j Browser](http://localhost:7475)

바이오 실습 DB에서 코드 상자 하나씩 순서대로 실행합니다. 각 조회는 읽기 전용입니다.

## 원래 이름을 입력합니다

가상 과제 PRJ-ONC-045의 표기를 그대로 사용합니다.

```cypher
:params {name: "HER1"}
```

## 유전자와 표적을 대조합니다

표준 기호 또는 별칭이 맞는 유전자를 찾고 같은 Ensembl ID로 표적을 연결합니다.

```cypher
MATCH (g:Gene) WHERE g.symbol=$name OR $name IN g.aliases
MATCH (t:Target {ensembl_id:g.ensembl_id})
RETURN $name AS original_name,g.symbol AS canonical_symbol,g.ensembl_id AS gene_id,t.target_id AS target_id;
```

## 결과 대조

HER1 → EGFR → ENSG00000146648 → TGT:ENSG00000146648 순으로 읽습니다. [식별자 지도](identifier_map-completed.csv)에서 같은 유전자를 가리키는지 확인합니다. 가상 과제 012와 045의 원래 이름과 과제 번호는 각각 보존합니다.
