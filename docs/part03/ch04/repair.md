# 269장 · 빠진 출처 연결 하나만 복구하기

[Ch4 순서](README.md) · [시작본](../../../examples/part03/ch04/start.json) · [완성본](../../../examples/part03/ch04/completed.json) · [검사 함수](../../../examples/part03/reference/labs/bio-target-agent/scripts/check_exercise.py#L46-L60)

강의용 `bio-target-agent` 폴더에서 시작합니다. `data/exercises/from_source/start.json`은 그대로 두고 같은 폴더에 `work.json`을 만듭니다. 기존 작업본이 있으면 다른 연습 사본에서 진행합니다. 실습 DB에는 쓰지 않습니다.

① 터미널에서 시작본을 검사합니다. 여기서는 FAIL이 예상 결과입니다.

```bash
uv run python scripts/check_exercise.py from_source --start
```

② 터미널에서 작업본을 만듭니다. 기존 파일이 있다면 별도 실습 사본을 사용합니다.

```bash
cp -n data/exercises/from_source/start.json data/exercises/from_source/work.json
```

③ VS Code에서 work.json의 from_source 배열 안에 붙입니다. ev_demo_1 다음, ev_demo_3 앞에 쉼표까지 넣고 저장합니다.

```text
{"evidence": "ev_demo_2", "source": "europepmc@26.09"},
```

④ 터미널에서 작업본을 검사합니다. 첫 줄이 work.json인지 확인합니다.

```bash
uv run python scripts/check_exercise.py from_source
```

## 교정 전후 기록

|검사 대상|근거|출처 연결|위반|판정|
|---|---:|---:|---:|---|
|start.json|3|2|1|FAIL · ev_demo_2의 FROM_SOURCE 0개|
|work.json|3|3|0|PASS|

근거의 `datasource`는 이름이고 `from_source`는 연결 목록입니다. 둘째 근거의 이름으로 sources를 찾아 버전을 포함한 번호를 연결합니다. 논문 번호는 여기에 넣지 않습니다.

[다음 · 두 조회에서 같은 근거 번호 사용](queries.md)
