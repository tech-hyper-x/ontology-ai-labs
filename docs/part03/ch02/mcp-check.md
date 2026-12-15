# 226~228장 · Open Targets 공식 MCP와 저장본 비교

[공식 안내](https://platform-docs.opentargets.org/data-access/model-context-protocol) · [조회 코드](../../../examples/part03/ch02/S200_01_official_mcp.py) · [저장본 점검](snapshot.md)

공식 서버 `https://mcp.platform.opentargets.org/mcp`에 공개 질환 ID만 보내고, 반환된 첫 50개에서 EGFR을 찾습니다. 사내 과제나 키를 전송하지 않습니다. 수업용 그래프는 그대로 둡니다.

## 도구 확인

제공 프로젝트의 `labs/bio-target-agent`에서 첫 명령만 실행합니다. 실행 결과에서 도구 이름과 입력 항목을 확인합니다.

```bash
uv run python ../../examples/part03/ch02/S200_01_official_mcp.py list | python3 ../../examples/part03/ch02/ch02_review.py tools
```

```text
query_open_targets_graphql
inputs: query_string, variables
```

## 같은 질환과 표적 조회

```bash
uv run python ../../examples/part03/ch02/S200_01_official_mcp.py query
```

먼저 disease가 MONDO_0005233인지, target이 EGFR인지, target_found_in_scope가 true인지 확인합니다. 응답에 후보가 없으면 점수를 0으로 기록하지 않습니다. 연결이 지연되면 아래 예시로 진행합니다.

## 저장한 응답

**2026-12-15 16:30:52 KST**에 확인한 결과입니다. 지금 실행한 결과와 날짜와 값이 다를 수 있습니다.

```json
{
  "release": {
    "year": "26",
    "month": "12"
  },
  "disease": "MONDO_0005233",
  "target": "EGFR",
  "association_score": 0.8873765936982101,
  "scope": "first 50 associated targets",
  "target_found_in_scope": true
}
```

|비교 대상|릴리스|확인 시점|EGFR 연관 점수 (소수 넷째 자리)|
|---|---|---|---|
|Ch1 비교표의 저장본|26.09|2026-10-26 수집|0.8884|
|공식 MCP 응답 예시|26.12|2026-12-15 조회|0.8874|

같은 질환과 표적을 조회해도 자료의 판이 달라졌습니다. 이 차이만으로 점수가 변한 원인까지 단정할 수 없습니다. 기준표의 C2·D2를 유지하고 H2 메모 끝에 ‘공식 조회는 별도 기록’을 덧붙입니다. 오늘 직접 조회한 값은 조회 시각, 조건, 릴리스와 함께 따로 남깁니다.
