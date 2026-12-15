# Part 3 Ch3 · 표적에서 근거로, 문장에서 인용으로

[Ch2의 과제 두 건](../../../examples/part03/ch02/identifier_mapping-completed.csv)이 가리키는 EGFR에서 시작합니다. 표적과 질환을 연결한 기록과 보고서에 쓴 문장을 구분하고, 각각 어느 근거로 이어지는지 직접 확인합니다.

## 실행 환경

강의에서 준비한 바이오 프로젝트와 [Neo4j Browser](http://localhost:7475/)를 사용합니다. Bolt 포트는 `7688`입니다. 조회문은 모두 읽기 전용입니다. 기존 그래프와 저장 질문을 사용하므로 재수집, DB 재적재, 색인 재구성, 외부 임베딩 요청이 필요하지 않습니다. 공개 저장소에는 실습 예제와 작성표가 있습니다.

**상자 한 개씩 실행합니다.** `:params`는 Browser에서 입력값을 등록하는 명령입니다. 그다음 상자의 본문을 첫 MATCH 또는 OPTIONAL MATCH부터 마지막 세미콜론까지 따로 실행합니다. 번호가 없는 상태로 중간의 WHERE나 WITH만 실행하지 않습니다.

## 장표 번호별 실습

|장표|순서|화면에서 확인할 것|
|---|---|---|
|239~242|[업무 질문 세 가지](slide-214.md) → [관계의 출발점](slide-213.md)|근거 번호, 논문 번호, 문장에 쓰인 표적|
|243~244|[원본 일부](record.md) → [연관과 주장](slide-216.md)|048e로 시작하는 임상 근거와 37b8로 시작하는 다른 근거|
|245~247|[스키마와 관계표](slide-219.md)|부품표 개정판처럼 릴리스를 구분하고 표의 4·5행 작성|
|248|[같은 근거로 출처와 논문 조회](slide-220.md)|출처와 논문 번호가 있어도 초록이 비어 있는 사례|
|249|[세 가지 검사](slide-221.md)|숫자 0이 담긴 한 행과 위반 행이 없는 두 결과|
|250~251|[인용 오류 대조](slide-222.md)|CLM-003의 대상 불일치, CLM-004의 존재하지 않는 ID|
|252~253|[해석 범위](slide-224.md) → [유형별 점수](slide-225.md)|EGFR · MONDO_0005233 · 26.09|
|254~256|[점수와 건수](slide-225.md#255장) → [해석표 작성](interpret.md)|전체 30,754건, Europe PMC 29,222건, 같은 출처의 적재 근거 370건|
|257~259|[키워드](slide-229.md) → [벡터](slide-230.md) → [결합](slide-231.md) → [검색 관찰표](search.md)|같은 질문에서 첫 논문과 근거 표적 비교|
|260~261|[CLM-006 재검토](slide-222.md#260장) → [다음 검사](slide-233.md)|연결된 자료가 문장을 지지하는지 따로 검토|

## 실습 작성표

시작본을 다운로드해 스프레드시트에서 셀을 편집합니다. 원래의 빈 양식도 함께 제공합니다.

|용도|빈 양식|촬영용 시작본|완성표|
|---|---|---|---|
|관계 명세|[빈 표](../../../examples/part03/ch03/relation_worksheet.csv)|[B4:D5 입력](../../../examples/part03/ch03/relation-start.csv)|[두 행 대조](../../../examples/part03/ch03/relation_answers.csv)|
|해석 범위|[빈 표](../../../examples/part03/ch03/interpretation_worksheet.csv)|[E2·F2 입력](../../../examples/part03/ch03/interpretation-start.csv)|[관찰과 후속 확인](../../../examples/part03/ch03/interpretation_worksheet-completed.csv)|
|검색 관찰|[빈 표](../../../examples/part03/ch03/search_observation.csv)|[C·F열 입력](../../../examples/part03/ch03/search-start.csv)|[세 결과 대조](../../../examples/part03/ch03/search_observation-completed.csv)|

[전체 조회 파일과 실행 순서](slide-212.md)
