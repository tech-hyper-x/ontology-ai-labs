# 314장 · 사본의 세 곳 고치기

이미 작업한 `work.yaml`이 있다면 별도 이름으로 보관합니다. `-n`은 기존 파일을 덮어쓰지 않습니다.


### 1. 사본 준비 · 터미널에서 실행

```bash
cp -n data/exercises/report_review/start.yaml data/exercises/report_review/work.yaml
```



### 2. 작업본 열기 · VS Code에서 ⌘P 또는 Ctrl+P로 열기

```text
data/exercises/report_review/work.yaml:5
```

파일 탭의 이름이 `work.yaml`이고 5행에 EGFR, 9행에 빈 목록이 있는지 확인합니다. 파일 전체를 한꺼번에 바꾸지 않습니다.


### 3. 5행의 이름 · 선택한 부분만 교체

```text
MET
```

5행 `headline`의 EGFR만 위 값으로 바꿉니다. 점수는 유지합니다.

### 4. 8행의 숫자 · 선택한 부분만 교체

```text
0.7356
```

8행 `text` 안의 0.8739만 바꿉니다. 윗줄의 MET 점수와 같은 줄의 대상 및 참조는 그대로 둡니다.

### 5. 9행의 참조 · 선택한 부분만 교체

```text
[KRAS-SCORE]
```

9행 `refs:` 오른쪽의 `[]` 전체를 위 값으로 교체합니다. 들여쓰기와 10~13행을 유지하고 저장합니다. [수정 예시](../../../examples/part03/ch07/report-completed.yaml)와 비교합니다.

다음은 [작업본 검사](verify.md)입니다.

[Ch7 실습 목록](README.md)
