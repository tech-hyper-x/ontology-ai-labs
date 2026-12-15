# 287장 · 선정한 문서의 근거 카드

[조회문](../../../examples/part03/ch05/05_card.cypher)에서 결합 1위의 PMID를 다시 사용합니다. [Neo4j](http://localhost:7475/) 결과에서 제목과 초록 앞 260자를 구분합니다.

### ① · 선택한 논문

```cypher
MATCH (p:Paper {pmid:'40505315'})
RETURN p.pmid AS pmid, p.title AS title, p.has_abstract AS has_abstract,
       left(p.abstract, 260) AS opening;
```

[빈 카드](../../../examples/part03/ch05/card-start.csv)를 다운로드해 스프레드시트로 열고 [작성 예시](../../../examples/part03/ch05/card-completed.csv)와 비교합니다.

| 셀 | 입력 | 확인한 위치 |
|---|---|---|
| A2 | Q-RESIST | example |
| B2 | EGFR | target |
| C2 | 40505315 | pmid |
| D2 | 제목 | title |
| E2 | acquired resistance | 제목에서 직접 읽은 표현 |
| F2 | 제목만으로 특정 기전의 타당성 판단 보류 | 특정 설명을 검토하려면 해당 본문을 더 읽어야 함 |

[다음 장의 MET 인용 검토](review.md)는 별도 사례입니다.
