# 292~293장 · 질문 한 문장을 두 요청으로 나누기

> 비소세포폐암에서 HER1과 관련된 근거를 찾아 주세요.

[호출표](../../../examples/part03/ch06/calls-start.csv)의 첫 두 줄을 봅니다. 표적 종류와 별칭으로 먼저 이름을 확인하고, 질환은 두 번째 호출에 넘깁니다. 비교와 인용은 표의 나머지 두 줄에서 다룹니다.

VS Code에서 강의용 프로젝트를 열고 ⌘P에 아래 경로를 넣습니다. 같은 파일에서 ⌃G로 줄 번호를 바꿉니다.

### ① · 도구 등록 파일

```text
src/bio_target_agent/mcp_server.py:62
```

| 위치 | 도구 | 입력 기준 | 확인할 항목 |
|---|---|---|---|
| 62행 | resolve_entity | 이름과 필요시 개체 종류 | resolved.id, ambiguous |
| 80행 | get_target_evidence | target 한 개와 disease | 표적·질환의 연관 관계와 대표 근거 |
| 109행 | score_target | targets 목록과 disease, policy | 항목별 가중 점수와 순위 |
| 124행 | check_citation_link | target, evidence_ids, 필요한 경우 claim_id와 disease | 실제 연결된 표적과 질환 |

같은 이름이 여러 대상과 연결되면 candidates에서 종류와 식별자를 비교합니다. 식별이 되지 않으면 추가 조건을 확인할 때까지 다음 조회를 보류합니다. [별칭 확인 실습](resolve.md)
