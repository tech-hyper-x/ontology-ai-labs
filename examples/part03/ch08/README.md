# Ch8 평가 자료

[317~324장 실습 가이드](../../../docs/part03/ch08/README.md)를 따라갑니다. [채점표 시작본](search-start.csv)과 [완성본](search-completed.csv), [검토 시작본](review-start.csv)과 [검토 예시](review-completed.csv)를 짝으로 제공합니다.

## 공개 자료로 숫자 확인

저장소 루트에서 다음 명령을 하나씩 실행합니다. uv가 PyYAML을 설치할 때 최초 한 번 네트워크가 필요할 수 있습니다.


```bash
uv run --with pyyaml python examples/part03/ch08/ch08_review.py search
```



```bash
uv run --with pyyaml python examples/part03/ch08/ch08_review.py tools
```



```bash
uv run --with pyyaml python examples/part03/ch08/ch08_review.py paths
```



```bash
uv run --with pyyaml python examples/part03/ch08/ch08_review.py summary
```

공개 예제는 이 폴더에 있는 [평가 문항 발췌](criteria.yaml), [채점 행 발췌](results-sample.csv), [검토 상태](review-status.csv)를 읽습니다. 실습 프로젝트에 집계 스크립트만 복사하면 강의용 원본을 사용합니다. 새 평가를 실행하거나 저장된 결과를 덮어쓰지 않습니다.

그래프 조회는 강의용 바이오 DB를 사용합니다. [경로 확인](check-paths.cypher)과 [원문 구절 조회](paper.cypher)는 별도로 실행합니다. 사본 형식 검사는 강의용 프로젝트의 검사 스크립트에서 실행합니다.
