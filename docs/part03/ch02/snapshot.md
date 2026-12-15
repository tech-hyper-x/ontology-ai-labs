# 수집 기준표와 공개 자료 범위

## 221~222장 · 날짜 세 개를 구분합니다

[완성표](../../../examples/part03/ch02/snapshot_manifest-completed.csv)의 첫 데이터 행과 마지막 행을 비교한 뒤 [시작본](../../../examples/part03/ch02/snapshot_manifest-start.csv)을 다운로드합니다. 스프레드시트에서 C·D열을 텍스트로 엽니다. 아래 순서대로 저장본을 확인하면서 입력합니다.

|셀|입력할 값|원본에서 확인할 위치|
|---|---|---|
|C2|`26.09`|`data/raw/opentargets/snapshot.json`의 `meta.dataVersion`에서 year와 month를 읽습니다. API 버전과 구분합니다.|
|D2|`2026-10-26`|같은 파일에서 `retrieved_at`을 찾습니다. 수업용 파일을 받은 날입니다.|
|H4|`PRJ-ONC-045 · as_of 2026-09-30`|`data/processed/internal/internal_pipeline.csv`의 045행에서 상태를 판단한 날짜입니다.|
|E2|`연관 상위 50 / 후보 3`|아래 출력의 saved_rows와 개별 후보 목록을 대조합니다.|
|E3|`그래프 Paper 2204건 · 초록 보유 146건`|문헌 레코드 수와 초록이 있는 레코드 수를 각각 확인합니다.|

## 공개 자료 범위

223장에서 [ch02_review.py](../../../examples/part03/ch02/ch02_review.py)의 `snapshot`을 엽니다. `associatedTargets.count`는 원천의 전체 건수, `rows`는 저장한 행, `targets`는 상세 자료를 준비한 후보입니다. 제공 프로젝트의 `labs/bio-target-agent`에서 실행합니다.

```bash
python3 ../../examples/part03/ch02/ch02_review.py snapshot
```

```text
release         26.09
disease         MONDO_0005233
source_total    13555
saved_rows      50
symbol   rank    score
EGFR        1   0.8884
KRAS        2   0.8338
MET         6   0.8057
papers_total          2204
papers_with_abstract  146
```

순위는 저장된 행의 순서입니다. MET는 여섯 번째에 있습니다. 세 후보가 곧 상위 세 행이라는 뜻은 아닙니다. 문헌 수는 `data/processed/data_inventory.json`을 읽은 값입니다.

## 원본에서 표적까지

224장은 VS Code에서 아래 세 파일을 차례로 엽니다.

1. `data/processed/internal/internal_pipeline.csv` 3행에서 PRJ-ONC-045의 HER1을 찾습니다.
2. `data/processed/crosswalk.csv` 6행에서 HER1 → EGFR → ENSG00000146648과 출처 internal을 확인합니다.
3. `data/processed/graph/nodes_Target.json`에서 `TGT:ENSG00000146648`을 검색합니다. 원래 과제명은 과제 파일에 남습니다.

225장은 읽기만 합니다. `scripts/build_dataset.py`의 main에서 원천을 다시 받는 --fetch와 파일을 만드는 build 단계를 구분합니다. `src/bio_target_agent/graph/load.py` 34행에 기존 그래프를 삭제하는 코드가 있으므로 적재를 실행하지 않습니다.

## 별칭 처리

231~232장에는 `src/bio_target_agent/foundation/build.py`를 엽니다. 36행의 EXTRA_ALIASES와 137~142행에서 이름 사전을 만드는 부분을 확인합니다. 266~275행에서 원래 표기를 보존하고, 대응하는 표적이 있으면 TARGETS로 연결하고 없으면 검토 목록에 남깁니다. 이어서 [별칭 시작본](slide-206.md)으로 이동합니다.
