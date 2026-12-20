# Part 4 Ch2 · 답을 전달하기 전 마지막 검토

[Ch1](../ch01/README.md)에서 같은 실행 기록도 받는 사람에 따라 보여 줄 범위가 달랐습니다. 이번에는 공유가 허용된 답변을 검토합니다. 계산이 맞는데 답변에 단위가 잘못 붙었거나, 논문을 찾았는데 결론이 원문과 다르면 어디까지 돌아가야 할까요?

## 344~346장 · 준비

터미널에서 `ontology-ai-labs` 저장소 최상위 폴더를 엽니다. `ls`를 입력했을 때 `docs`, `examples`, `labs`가 함께 보이는 위치입니다. 두 명령 모두 [설치 가이드](../../setup/README.md)에서 준비한 uv와 같은 파이썬 환경을 씁니다. 저장된 사례를 읽으므로 실시간 모델 호출이나 DB 재적재가 필요 없습니다.

| 장표 | 작성할 표 | 처음부터 작성 | 수업과 같은 상태에서 시작 | 대조용 |
| --- | --- | --- | --- | --- |
| 350 | 실패 비교 | [failure-start.csv](../../../examples/part04/ch02/failure-start.csv) | [failure-demo.csv](../../../examples/part04/ch02/failure-demo.csv) | [failure-completed.csv](../../../examples/part04/ch02/failure-completed.csv) |
| 351 | 우선순위 | [priorities-start.csv](../../../examples/part04/ch02/priorities-start.csv) | [priorities-demo.csv](../../../examples/part04/ch02/priorities-demo.csv) | [priorities-completed.csv](../../../examples/part04/ch02/priorities-completed.csv) |
| 352 | 업무 질문 | [question-start.csv](../../../examples/part04/ch02/question-start.csv) | [question-demo.csv](../../../examples/part04/ch02/question-demo.csv) | [question-completed.csv](../../../examples/part04/ch02/question-completed.csv) |

수업을 따라갈 때는 가운데 **demo** 파일 세 개를 각각 열고 **Download raw file**로 저장합니다. 스프레드시트에서 UTF-8, 쉼표 구분으로 열고 품번과 계산식은 텍스트로 유지합니다. 첫 행은 머리글입니다. 입력을 마치면 오른쪽 완성표와 대조합니다.

<a id="score"></a>

## 347장 · 서보 수량과 단위

[채점 사례의 단위 오류](../../part02/ch08/worksheets/score-cases.json#L34-L60)에서 46행 `conclusion`의 200팩과 53~55행 계산의 200 ea를 비교합니다. [생산 대수 사례](../../part02/ch08/worksheets/score-cases.json#L173-L198)에서는 185행의 100대와 192행의 50대를 비교합니다.

왼쪽 `tool_correct`는 도구 결과, 오른쪽 `answer_correct`는 최종 답변에 대한 자동 판정입니다. 아래 명령을 한 번 실행하고 결과를 348장까지 남겨 둡니다.

```sh
uv run --project labs/mfg-bom-agent python examples/part02/ch08/ch08_score.py --check
```

| 문항과 사례 | tool_correct | answer_correct | 해석 |
| --- | --- | --- | --- |
| G01 서보 수량 정상 | true | true | 로버 50대에 필요한 서보는 낱개 200개입니다. |
| G01 서보 단위 오류 | true | false | 계산은 맞지만 답변에서 200팩으로 바뀌었습니다. `wrong_unit`을 확인합니다. |
| G01 생산 대수 불일치 | true | true | 수량과 단위만으로는 50대와 100대 차이를 잡지 못합니다. 사람이 생산 조건을 확인합니다. |

‘예상 판정 8건 일치’에는 의도한 오류를 찾아낸 경우도 들어갑니다.

## 348장 · 조립품이 사라진 곳

[제조 평가 기록](../../../labs/mfg-bom-agent/docs/EVAL_RESULTS.md#L94-L107)에서 ‘도구는 경로를 맞게 돌려줬지만’을 찾고 G30의 결론을 읽습니다. 이어서 기록을 바탕으로 만든 [교육용 사례](../../part02/ch08/worksheets/score-cases.json#L118-L143)를 엽니다. 135~139행의 경로에는 `Rover → drive wheel → motor`가 있지만 130행 결론에는 중간 조립품이 빠졌습니다. 터미널 G30의 `true / false / missing_item`과 대조합니다. 이 경우에는 경로를 문장으로 옮기는 부분부터 점검합니다.

<a id="citation"></a>

## 349장 · 인용 경로와 문장 대조

기대경로는 미리 정한 판정, 실제경로는 검사에서 얻은 판정입니다. 판정일치는 이 두 값이 같은지를 뜻합니다. 같은 터미널에서 아래 명령을 실행합니다. 제조 실습 환경에 설치된 파이썬으로 Part 3의 저장된 인용 사례를 읽습니다.

```sh
uv run --project labs/mfg-bom-agent python examples/part03/ch08/ch08_review.py paths
```

- **CIT-003**은 `False / False / True`입니다. KRAS에 관한 주장에 EGFR 근거가 연결된 오류를 예상대로 찾아냈습니다. 오른쪽에 `wrong_target`이 보입니다.
- **CIT-006**은 `True / True / True`입니다. 경로 검사를 통과한 뒤 [CLM-006 원문](../../../examples/part03/reference/labs/bio-target-agent/data/golden/claims.yaml#L32-L36)의 ‘보고되지 않았다’를 읽습니다. [검토표](../../../examples/part03/ch08/review-completed.csv)에서 논문 번호를 확인하고 [초록](https://pubmed.ncbi.nlm.nih.gov/38843488/)에서 `treatment-related adverse events`를 찾습니다. 원문에 사례가 기록돼 있으므로 예시 문장은 수정이 필요합니다.

‘기대 판정 일치 6/6’은 경로 검사 기준입니다. 문장이 원문 취지를 유지하는지는 구절을 열어 확인합니다.

## 350~352장 · 직접 작성할 셀

1. **실패 비교표**에서 G01의 C2~E2에 ‘200팩으로 표기’, ‘답변의 단위’, ‘정상 답과 단위 오류를 함께 검사’를 적습니다. CLM-006의 C5~E5는 ‘보고되지 않았다고 서술’, ‘인용 문장’, ‘원문 구절과 수정 문장 대조’입니다. 가운데 두 사례와 비교합니다.
2. **우선순위표**에서 서보 수량을 다른 팀에 전달하는 상황을 가정합니다. B2~C2는 ‘공유 범위’와 ‘담당 팀과 다른 팀의 요약 비교’, B3~C3은 ‘생산 대수’와 ‘계산 50대와 답변 100대’, B4~C4는 ‘수량 단위’와 ‘200 ea와 200팩’입니다. D열을 읽고 어떤 경우에 전달을 멈출지 확인합니다.
3. **업무 질문표**에서는 [부품표](../../part02/ch01/reference/parts_list/parts_list.csv)에서 `2000-0025-0002`를 찾습니다. 머리글을 포함한 11번째 줄의 `rocker bogie`, `servo`에 해당합니다. `# req in assy`가 2이고 `assembly multiplier`가 2입니다. [기존 질문 예시](../../part02/ch08/worksheets/transfer-question-completed.md)처럼 개정판과 품번을 고정하고 생산 대수만 바꿉니다. C2에 ‘20대’, D2에 ‘80개’, E2에 ‘2 × 2 × 20 = 80 ea’를 넣습니다. 이 값은 부품표에서 직접 계산한 기대값입니다. 도구의 응답과 비교할 때는 F2에 적힌 조건을 먼저 확인합니다.

[질문 완성표](../../../examples/part04/ch02/question-completed.csv)와 직접 적은 값을 대조합니다. 생산 대수만 바꾼 두 문항을 함께 보관합니다. 한 대당 서보 4개를 기준으로 20대는 80개, 50대는 200개입니다. 수량과 함께 실제 계산에 사용한 대수도 확인합니다.

<a id="wrap"></a>

## 353장 · 내 업무에 적용하기

‘이 부품을 바꾸면 비용이 얼마나 달라집니까?’라는 질문에서 출발했습니다. **Part 1**에서 질문에 필요한 데이터·관계·문서·도구를 정리했고 **Part 2**에서는 휠이 쓰이는 위치와 구매 단위까지 확인해야 비용을 계산할 수 있었습니다. **Part 3**에서는 논문이 연결된 뒤에도 인용한 구절까지 읽어야 했습니다. **Part 4**에서는 그 답을 누가 볼 수 있고 어떤 경우에 전달을 보류할지 정했습니다.

동료가 자주 묻는 질문을 하나 골라 [빈 질문표](../../../examples/part04/ch02/question-start.csv)에 적어 보세요. 조건을 하나만 바꾸고 동료와 각자 같은 원본에서 답을 구합니다. 두 값이 다르면 단위와 기준일, 사용한 자료의 판부터 대조합니다. 두 분이 합의한 기준과 보류 조건까지 적으면 다음번 변경을 검사할 첫 문항이 됩니다.

[제조 채점 사례](../../part02/ch08/worksheets/score-cases.json) · [인용 검토표](../../../examples/part03/ch08/review-completed.csv) · [실패 비교](../../../examples/part04/ch02/failure-completed.csv) · [전달 조건](../../../examples/part04/ch02/priorities-completed.csv) · [업무 질문](../../../examples/part04/ch02/question-completed.csv)
