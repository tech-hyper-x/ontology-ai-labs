# 325장 · 실행 기록으로 돌아가기

연습용 `work.yaml`과 구분합니다. 314장에서 본 실행 번호를 다시 확인합니다.


### 1. 검토 기록 열기 · VS Code에서 ⌘P 또는 Ctrl+P로 열기

```text
outputs/runs/160814-bbf90b.jsonl:46
```

43행 작성, 44~45행 인용 경로 1건 확인, 46행 검토를 순서대로 봅니다. 경로가 이어져도 문장의 지표까지 일치한다는 보장은 없습니다.

### 2. 검토 네 줄 · 터미널에서 실행

```bash
uv run python scripts/ch07_trace.py review
```



```text
run_id 160814-bbf90b
46 인용 검토 failed · 확인 12 · 실패 1 · 뺀 주장 0 · 문제 wrong_metric → 다시 쓰기 요청
47 리포트 작성 (다시 쓰기) compare-targets
48 인용 검토 passed · 확인 9 · 실패 0 · 뺀 주장 1 · 문제 missing_reference
49 completed rewrites 1 removed 1
```

- 46행은 `wrong_metric`입니다. 요약만으로 잘못 쓴 문구를 복원할 수는 없습니다.
- 47행에서 리포트를 다시 씁니다. 앞의 확인 12건과 다음 확인 9건은 서로 다른 초안에서 센 값입니다.
- 48행에서 참조가 빠진 주장 한 건을 제외한 후 통과했습니다. 49행의 완료와 제외 건수를 함께 읽습니다.


### 3. 검토 분기 · VS Code에서 ⌘P 또는 Ctrl+P로 열기

```text
src/bio_target_agent/workflows/target_agent.py:331
```

344행의 검토 호출과 347행의 재작성 횟수, 고정 모드 조건을 확인합니다. 350행에서 부르는 `src/bio_target_agent/workflows/report.py`의 `drop_failed`를 618행부터 읽습니다. 남은 주장이 없거나 핵심 결론이 실패하면 통과하지 않습니다. 도구를 다시 호출해 같은 값을 구하는 과정과 리포트를 다시 쓰는 과정을 구분합니다.

Ch8에서는 한 번의 실행을 넘어 여러 기준 문항을 비교합니다.

### 리포트 검토가 끝나는 조건

VS Code에서 `src/bio_target_agent/workflows/target_agent.py:426`을 엽니다. 426~428행에서 보고서 작성과 검토의 순서를 짚고 358~360행 `route_after_review`를 확인합니다. 재작성할 때는 보고서 작성 단계로 돌아갑니다. 마지막 줄의 completed는 실행이 끝났다는 뜻입니다. 재작성 횟수와 제외한 주장 수는 따로 읽습니다.

[Ch7 실습 목록](README.md)
