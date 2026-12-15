# 256장 · 관찰 사실과 다음 확인을 나누는 법

[Ch3 실습 순서](README.md)

[248장의 논문 조회](slide-220.md)에서 :params와 본문을 각각 실행합니다. [시작본](../../../examples/part03/ch03/interpretation-start.csv)의 A2~D2는 근거 번호, 유형, 출처와 수집일이 채워져 있습니다. 첫 데이터 행만 편집합니다.

|셀|입력할 문구|화면에서 확인한 이유|
|---|---|---|
|E2 observed_fact|PMID 35343187 연결, 초록 미적재|has_abstract가 false이고 abstract가 null입니다.|
|F2 additional_checks|원문에서 해당 문장 확인 필요|논문에 초록이 실제로 없는지, 인용할 문장이 있는지는 별도 확인이 필요합니다.|

[완성표](../../../examples/part03/ch03/interpretation_worksheet-completed.csv)의 첫 행과 대조합니다. 다음 [문헌 검색](search.md)은 새로 읽을 논문을 고르는 실습입니다.
