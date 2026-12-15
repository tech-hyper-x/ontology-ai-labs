# 246~247장 · 화살표의 방향과 연결 개수

[Ch3 실습 순서](README.md)

[schema.yaml](../../../examples/part03/reference/labs/bio-target-agent/ontology/schema.yaml)의 116~118행과 125행을 봅니다. ① Target → Association → Evidence → Source를 읽은 뒤 ② Claim → Evidence를 읽습니다. 두 경로가 Evidence에서 만납니다.

## 두 행을 직접 작성합니다

[시작본](../../../examples/part03/ch03/relation-start.csv)을 내려받아 편집합니다. [빈 양식](../../../examples/part03/ch03/relation_worksheet.csv)은 처음부터 작성할 때 사용합니다. A열의 콜론 뒤는 도착점의 종류입니다. Cypher의 실제 관계 이름은 두 줄 모두 `FROM_SOURCE`입니다.

|셀|입력|이유|
|---|---|---|
|B4 / C4|Evidence / Source|근거에서 제공 출처로 이동합니다.|
|D4|정확히1개|자료 한 건의 출처와 릴리스를 특정합니다.|
|B5 / C5|Evidence / Paper|같은 근거에서 관련 논문으로 이동합니다.|
|D5|0개 이상|논문 번호가 없거나 여러 편일 수 있습니다.|

[완성표](../../../examples/part03/ch03/relation_answers.csv)의 4·5행과 대조합니다. F열은 규칙의 이유입니다. 이어서 [248장](slide-220.md)에서 같은 근거 번호를 사용합니다.
