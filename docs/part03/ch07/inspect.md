# 313장 · 첫 검사

[검사 코드](../../../examples/part03/reference/labs/bio-target-agent/scripts/check_exercise.py)에서 `check_report_review`를 찾습니다. 79~100행에서 순위표로 참조를 만들고 초안을 읽은 뒤 앱의 `review`를 호출합니다. 강의용 프로젝트의 `bio-target-agent` 폴더에서 실행합니다.


### 1. 시작본 검사 · 터미널에서 실행

```bash
uv run python scripts/check_exercise.py report_review --start
```

시작본은 의도적으로 실패합니다. 끝에 출력된 일반 복사 명령 대신 다음 장에서 기존 작업을 보호하는 `cp -n`을 사용합니다.

| 위치 | 판정 | 찾아갈 곳 |
|---|---|---|
| R1 | verified | 7행. 수정하지 않음 |
| R2 | wrong_entity | 8행. 다른 후보의 총점이 들어감 |
| R3 | missing_reference | 9행. 참조 목록이 비어 있음 |
| headline | wrong_entity, unsupported_headline | 5행. 같은 문장이 여러 번 표시됨 |

후보 설명은 세 건 중 한 건만 확인됩니다. 지적된 문장 위치는 모두 세 곳입니다.

다음은 [사본 만들기와 교정](edit.md)입니다.

[Ch7 실습 목록](README.md)
