# Part 2 · Ch6 — 수량·원가 계산과 MCP 도구

Ch5에서 찾은 서보 `2000-0025-0002`·rocker bogie 사용처와 문서 출처를 계산 입력으로 이어갑니다. 14강·15강 각20분 계획입니다. 설치·추가 연습 시간은 별도이며 실제 낭독 시간은 리허설로 확인합니다.

## 실습 작성표와 완성 예시

빈 양식을 복사해 작성하고, 같은 조건에서 나온 결과를 완성 예시와 대조합니다.

|작성표|빈 양식|완성 예시|
|---|---|---|
|수량·원가 계산 기록|[작성표](worksheets/calculation-record.csv)|[작성 예시](worksheets/calculation-record-completed.csv)|
|MCP 도구 계약|[작성표](worksheets/tool-contract.csv)|[작성 예시](worksheets/tool-contract-completed.csv)|

## 시작 위치와 준비

각 예제의 **전체 결과 보기**와 **요약 결과 보기** 중 하나를 골라 실행합니다. 두 명령은 같은 요청을 각각 새로 실행합니다. 요약은 macOS·Linux·WSL 터미널에서 출력 중 필요한 줄만 골라 보여 줍니다. 결과가 비거나 예상과 다르면 전체 출력에서 오류와 입력값을 확인합니다.

모든 Python 명령은 저장소의 `labs/mfg-bom-agent`에서 실행합니다. [설치](../../setup/README.md)와 Ch4 그래프 적재를 마친 상태를 전제로 합니다. Ch6에서는 DB를 재적재하거나 색인을 다시 만들지 않습니다.

```bash
cd ontology-ai-labs/labs/mfg-bom-agent
```

14강의 서보 조회에는 Ch4에서 적재한 Neo4j가 필요합니다. 이어지는 CSV 검산과 구매 함수 검사는 DB와 API 키 없이도 실행할 수 있습니다. 15강 업무 도구는 Neo4j가 필요하지만 LLM·임베딩 API는 호출하지 않습니다. HTTP 기본 주소는 `http://localhost:8000/mcp`이며 `.env`의 `MCP_URL` 설정을 사용합니다.

## 14강 · 서보를 찾고 수량과 금액 계산하기

137–139장에서 Ch5의 서보 진단 문서와 연결된 부품을 확인합니다. 이번에는 이 서보를 쓰는 로버 50대를 생산한다고 가정합니다. 계산 규칙은 [calc.py](../../../labs/mfg-bom-agent/src/mfg_bom_agent/tools/calc.py)에 있고, [업무 도구](../../../labs/mfg-bom-agent/src/mfg_bom_agent/tools/bom_tools.py)가 이 함수를 사용합니다. 다음 시간에는 [MCP 서버](../../../labs/mfg-bom-agent/src/mfg_bom_agent/mcp_server.py)를 통해 같은 도구를 호출합니다.

### 140장 · 서보 수량의 근거 확인

[서보 조회 실행 파일](queries/01-servo-usage.cypher)에는 판 선택과 투입 내역 조회가 모두 들어 있습니다. [Neo4j Browser](http://localhost:7474/browser/)에서 제조 실습 DB에 연결합니다. 다음 한 줄을 먼저 실행합니다.

```cypher
:params {revision: '6b2c5a9', part: '2000-0025-0002'}
```

이어서 아래 조회문을 처음부터 끝까지 한 번에 실행합니다. [판 선택](../../../labs/mfg-bom-agent/queries/_revision.cypher)과 [투입 내역 조회](../../../labs/mfg-bom-agent/queries/cq_02_usage_per_product.cypher)를 합친 문장입니다.

```cypher
MATCH (v:Revision)
WHERE ($revision IS NULL AND v.is_latest) OR v.revision_id = $revision
WITH v
MATCH (part:Part) WHERE part.part_id = $part OR part.sku = $part
MATCH (a:Assembly)-[:HAS_BOM_LINE]->(l:BOMLine {revision_id: v.revision_id})-[:REFERS_TO]->(part)
RETURN v.revision_id AS revision, part.sku AS sku, a.name AS assembly, l.raw_qty_text AS raw_qty,
       l.pack_size AS pack_size, l.qty_each_text AS qty_each, l.multiplier AS multiplier, l.unit AS unit,
       l.source_ref AS source_ref
ORDER BY assembly
```

결과의 `rocker bogie` 행에서 원천 수량 2, 팩 크기 1, 조립 배수 2를 확인합니다. 한 대에 4개이므로 50대에는 200개가 들어갑니다. `source_ref`의 `#row10`은 원본 부품표의 행을 가리킵니다.

1. [calc.py](../../../labs/mfg-bom-agent/src/mfg_bom_agent/tools/calc.py)의 수량·팩·금액 계산을 읽습니다. 그래프는 수량과 가격의 재료를 반환하고 Python 함수가 계산합니다.
2. 총소요량은 원천수량×팩크기×배수×생산대수입니다. 같은 부품의 모든 라인 소요량을 합한 뒤 구매 팩 수를 올립니다.
3. 소요 원가는 소요 낱개÷팩크기×팩당 단가입니다. 구매 팩 수는 max(올림(소요 낱개÷팩크기), MOQ)입니다. MOQ는 최소 팩 수이며 MOQ의 정수배로 구매하는 규칙이 아닙니다.
4. 금액은 Decimal로 중간 정밀도를 유지하고 각 출력 합계에서 HALF_UP 센트 반올림합니다. 반올림된 라인 표시값을 다시 합계 입력으로 쓰지 않습니다.

#### 142장 CSV 검산

실습 파일에서 스페이서 수량, 서보 50대분, 모터 인상액과 휠 변경 전후의 원가 차이를 확인합니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_calculate.py
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_calculate.py | grep -E '^  "(revision|spacer_each_per_product|servo_50_required_each|servo_50_requirement_cost|motor_15pct_1unit|motor_15pct_100units|wheel_cost_diff)"'
```

### 구매 계산 함수 검사

```bash
uv run pytest -q tests/test_calc.py
uv run python ../../examples/part02/ch06/ch06_purchase.py --check
```

마지막 명령은 미작성 상태에서 `NotImplementedError`가 납니다. [작성 파일](../../../examples/part02/ch06/ch06_purchase.py)의 calculate 함수에서 네 값을 작성합니다. `calc.cost_of_each`, `calc.money`, `calc.packs_to_buy`를 사용하세요. 입력 검증·함수 이름·check·기대값은 유지합니다. 작성 후 같은 명령을 다시 실행합니다. [해설](../../../examples/part02/ch06/ch06_purchase_solution.py)은 작성 후 대조합니다.

- 7개·4개입·팩당$10·MOQ1: 소요원가$17.50 / 구매2팩·$20.00 / 잔량1개. 교육용 예시입니다.
- 4개·4개입·팩당$10·MOQ5: 소요원가$10.00 / 구매5팩·$50.00 / 잔량16개.
- 실제 스페이서 7개: 4개입·팩당$3.49·MOQ1 → 구매2팩·$6.98·잔량1개. 소요원가는$6.11입니다.

[계산 기록표](worksheets/calculation-record.csv)에 조건과 단위를 기록합니다. 현재 모델에는 재고·입고 예정량 차감이 없으므로 **BOM 총소요량**이며 순소요량이 아닙니다. 운송비·세금·공임·폐기율도 포함하지 않습니다.

### 기준값과 판 비교

제공 스냅샷 최신 판 `6b2c5a9`: 서보50대200개·소요금액$6,398.00, 모터15% 인상은1대$38.69 /100대$3,869.10 증가. 1대 반올림값×100을 계산하지 않습니다. 기계부품 전체1대 소요원가는$1,330.38입니다.

휠 ECN `ECN-2024-06-18-72edc6e`는 `778fe3d`→`72edc6e`, 각 판의 기계부품 소요원가$1,255.66→$1,300.75로$45.09 증가입니다. 이전 휠5374X는 원천 팩 표기 미확인(pack_size1·배수3), 이후 휠은배수6입니다. **저장된 BOM·각 판의 기록 단가 비교**이며 실물 휠6개의 동등 견적 비교·최신 가격이 아닙니다. ECN도 커밋에서 재구성한 교육용 기록입니다.

## 15강 · 계약 → MCP 호출 → 결과 대조

한 터미널에서 서버를 실행합니다. 이미 같은 포트의 서버가 실행 중이면 중복 실행하지 않습니다.

```bash
uv run python -m mfg_bom_agent.mcp_server
```

터미널 1은 서버를 실행한 채 두고 **터미널 2**에서 `labs/mfg-bom-agent`로 이동합니다. 기본 연결 방식은 HTTP입니다. `--transport inprocess`를 붙이면 같은 프로세스에서 실행되므로 별도 서버의 연결 상태는 확인할 수 없습니다.

#### 154장 도구 목록과 연결 확인

전체 출력에서는 각 도구의 `inputSchema`를 볼 수 있습니다. 요약에서는 도구 이름 11개와 `ping`의 `status`가 `ok`인지 확인합니다. Neo4j 연결은 다음 사용처 조회로 확인합니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py list
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py list | grep -E '^    "(name|status)"|^  "protocol_error"'
```

#### 155장 서보 사용처

`where_used` 결과에서 `rocker bogie`의 수량 2와 배수 2를 곱하면 한 대에 4개입니다. `source_ref` 끝의 `#row10`으로 원본 행을 찾습니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py usage --revision 6b2c5a9
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py usage --revision 6b2c5a9 | grep -E '^  "(tool|protocol_error)"|^    "(part|units|revision|error)"|^        "(assembly|qty_each|multiplier|each_per_product|source_ref)"'
```

#### 155장 서보 소요량

`bom_explode`에서 한 대당 수량 `each_per_product`는 4개, 50대분 `required_each`는 200개입니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py explode --revision 6b2c5a9
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py explode --revision 6b2c5a9 | grep -E '^  "(tool|protocol_error)"|^    "(part|units|revision|error)"|^        "(sku|each_per_product|required_each)"'
```

#### 155장 서보 단종 가정

`change_impact`에서 기존 서보 200개의 소요 금액은 6,398.00달러입니다. 대체품 견적이 없어 추가 비용 `cost_diff`는 `null`입니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py servo --revision 6b2c5a9
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py servo --revision 6b2c5a9 | sed -n '/^  "protocol_error"/,$p' | grep -E '^  "protocol_error"|^    "(revision|error|hint|sku|units|required_each|requirement_cost|cost_diff|extra_cost)"'
```

### 156장 모터 요청 복사

[요청 원본](worksheets/tool-request.json)을 보존하고 같은 폴더에 실습용 사본을 만듭니다. `cp -n`은 기존 사본을 덮어쓰지 않습니다. 이전 실습에서 1대로 바꿨다면 사본의 `units`를 100으로 되돌리고 저장합니다.

```bash
cp -n ../../docs/part02/ch06/worksheets/tool-request.json ../../docs/part02/ch06/worksheets/tool-request-practice.json
```

```bash
grep '"units"' ../../docs/part02/ch06/worksheets/tool-request-practice.json
```

#### 156장 모터 100대와 1대 비교

1. 사본에서 `"units": 100`을 확인한 뒤 아래 명령 중 하나를 실행합니다. `cost_diff`는 `3869.10`입니다.
2. 사본의 `units`만 `1`로 바꿔 저장하고 **같은 명령**을 다시 실행합니다. `cost_diff`는 `38.69`입니다. 100대분은 합계에서 반올림하므로 1대분 표시 금액에 100을 곱한 값과 다릅니다.
3. 변경 전후 금액과 개정판을 [도구 계약표](worksheets/tool-contract.csv)에 기록합니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py custom --input ../../docs/part02/ch06/worksheets/tool-request-practice.json
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py custom --input ../../docs/part02/ch06/worksheets/tool-request-practice.json | sed -n '/^  "protocol_error"/,$p' | grep -E '^    "(revision|error|units|cost_before|cost_after|cost_diff)"'
```

클로드 코드에 변경을 맡길 때는 다음과 같이 요청합니다.

> `tool-request-practice.json` 사본의 생산 대수만 100에서 1로 바꿔 주세요. 원본 요청 파일, 계산 코드와 기대값은 그대로 두고 변경한 부분을 보여 주세요.

### 157장 빈 결과와 오류 구분

`protocol_error`가 `false`여도 `error`에 업무 오류가 있을 수 있습니다. 연결에 실패하면 터미널의 서버·네트워크 오류를 먼저 확인합니다.

#### 157장 미등록 품번

`9999-9999-9999`를 찾지 못한 이유와 `hint`를 읽습니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py missing
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py missing | grep -E '^  "protocol_error"|^    "(error|hint|sku|lines)"'
```

#### 157장 개정판에 없는 구형 모터

구형 모터는 등록돼 있지만 이 판에서는 쓰이지 않습니다. `error`는 `null`이고 `lines`는 비어 있습니다. `warnings`에서 이유를 확인합니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py absent --revision 6b2c5a9
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py absent --revision 6b2c5a9 | sed -En '/^  "protocol_error"/p; /^    "warnings": \[$/,/^    \]/p; /^    "(error|sku|lines)"/p'
```

#### 157장 생산 대수 오류

생산 대수 0을 거절한 이유를 `error`에서 확인합니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py invalid-units
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py invalid-units | grep -E '^  "protocol_error"|^    "(error|hint)"'
```

#### 157장 가격 인상률 누락

`value`가 빠진 요청에서 필요한 입력을 확인합니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py missing-value
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py missing-value | grep -E '^  "protocol_error"|^    "(error|hint)"'
```

### 추가 실습

#### 스페이서 구매

7개가 필요하면 4개입 2팩을 구매합니다. 구매액은 6.98달러이고 1개가 남습니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py purchase --revision 6b2c5a9
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py purchase --revision 6b2c5a9 | sed -n '/^  "protocol_error"/,$p' | grep -E '^  "protocol_error"|^    "(revision|error|hint|required_each|pack_size|packs_to_buy|purchase_amount|leftover_each)"'
```

#### 모터 단가 변경 기본 요청

실습용 사본 없이 모터 가격을 15% 올린 100대분을 계산합니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py motor --revision 6b2c5a9
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py motor --revision 6b2c5a9 | sed -n '/^  "protocol_error"/,$p' | grep -E '^  "protocol_error"|^    "(revision|error|hint|units|cost_before|cost_after|cost_diff)"'
```

#### 휠 변경 전후 원가

두 판의 기계 부품 전체 소요 원가 차이는 45.09달러입니다.

**전체 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py wheel
```

**요약 결과 보기**

```bash
uv run python ../../examples/part02/ch06/ch06_mcp.py wheel | sed -n '/^  "protocol_error"/,$p' | grep -E '^  "protocol_error"|^    "(revision|error|hint|ecn|revision_from|cost_before|cost_after|cost_diff)"'
```

## 결과 해석과 Ch7 인계

- `revision`: 조회한 BOM 판. null 입력은 최신 판 선택.
- `as_of`: 가격 관측 기준. 최신 판은2026-10-22 스냅샷, 과거 판은 코드가 커밋일을 관측 기준으로 사용합니다. 실제 거래가격 적용일이 아닙니다.
- `price_date`: 실제 가격 적용일 미상(null).
- `assumptions`: 단종·인상 시나리오, 교육용 MOQ 등의 가정.
- `warnings`: 구매금액과 소요원가 차이, 판에 없는 부품 등.
- 수량 단위ea·팩과 금액USD를 대조합니다. 현재 모든 응답에 currency·원천행이 자동 포함되는 것은 아닙니다. where_used.lines.source_ref와 원천 CSV를 함께 기록합니다.

서보 단종 가정의$6,398.00는 기존 부품 소요금액입니다. 단종 손실·교체 추가비용은 아니며 extra_cost는미확인입니다. 조회·계산은 도구가 수행하고 교체 결정은 담당자가 합니다.

Ch7에는 ① 계산기록표 ② 작성한구매함수 ③ 정상·오류호출 결과 ④ 질문↔도구표를 넘깁니다. 자동 도구선택·답변작성·인용검사는Ch7, Golden Set 전체평가는Ch8에서 진행합니다. CQ-03·04의전용도구누락도 Ch8 개선사례로 남깁니다.

[강사용 진행 메모](INSTRUCTOR.md)

## 장표 번호별 실습

- [140장 · 서보 투입 내역 조회](queries/01-servo-usage.cypher)
- [142장 · 팩 단위와 조립 배수의 적용 기준](slide-123.md)
- [145장 · 구매 계산 함수의 작성과 검증](slide-126.md)
- [146장 · 금액 합산 후 반올림](slide-127.md)
- [154장 · MCP 도구 목록과 입력 스키마 확인](slide-134.md)
- [156장 · 생산 대수 변경에 따른 계산 결과 비교](slide-136.md)
