# 206장 · 같은 질환과 릴리스로 후보 세 개 조회

[Ch1 전체 순서](README.md) · [원본 01_candidates.cypher](../../../examples/part03/ch01/01_candidates.cypher) · [Neo4j Browser](http://localhost:7475)

바이오 실습 DB에서 코드 상자 하나씩 순서대로 실행합니다. 각 조회는 읽기 전용입니다.

## 질환과 자료 버전을 등록합니다

비교표 B2와 C2를 대조합니다.

```cypher
:params {disease: "MONDO_0005233", release: "26.09"}
```

## 세 후보를 조회합니다

표적과 질환이 연결된 기록 중 세 이름과 릴리스를 조건으로 고릅니다. 표의 순서는 연관 점수 내림차순입니다.

```cypher
MATCH (t:Target)-[:HAS_ASSOCIATION]->(a:Association)-[:FOR_DISEASE]->(d:Disease {mondo_id:$disease})
WHERE t.symbol IN ['EGFR','KRAS','MET'] AND a.release=$release
RETURN t.symbol AS symbol,t.target_id AS target_id,a.score AS association_score,a.rank AS overall_rank,a.release AS release,a.types AS evidence_types
ORDER BY association_score DESC;
```

## 결과 대조

|표적|association_score|overall_rank|release|
|---|---|---|---|
|EGFR|0.8884|1|26.09|
|KRAS|0.8338|2|26.09|
|MET|0.8057|6|26.09|

MET는 고른 세 후보 중 세 번째이며 전체 순위는 6위입니다. [비교표](candidate_comparison-start.csv)의 D열에 점수를 옮깁니다. target_id는 표적 식별자입니다. 개별 근거의 번호는 [213장](slide-187.md)에서 찾습니다.
