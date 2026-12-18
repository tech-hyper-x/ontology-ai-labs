# 284~285장 · PMID로 원본과 가공본 대조하기

VS Code에서 ⌘P로 다음 파일을 열고 ⌘F로 같은 번호를 찾습니다. 긴 줄은 ⌥Z로 줄바꿈합니다.

1. `data/raw/pubmed/abstracts.json`의 `pmid`와 제목 첫 부분인 `Structure-based classification`을 확인합니다.
2. `data/processed/graph/nodes_Paper.json`에서 같은 제목과 초록, `has_abstract`가 참인지 확인합니다.

### ① · 논문 번호

```text
34526717
```

[논문 범위](../../../examples/part03/ch05/01_paper_scope.cypher)에서 전체 건수와 조건이 참인 건수를 동시에 셉니다. [출처별 집계](../../../examples/part03/ch05/02_chunk_sources.cypher)에서는 검색용 Chunk를 source로 묶고 embedding 값이 있는 수를 대조합니다. [Neo4j](http://localhost:7475/)에 아래 두 블록을 하나씩 붙여 넣어 Run을 누르고 Table을 봅니다.

### ① · 논문 범위

```cypher
MATCH (p:Paper)
RETURN count(p) AS papers,
       count(CASE WHEN p.has_abstract THEN 1 END) AS with_abstract,
       count(CASE WHEN p:Chunk THEN 1 END) AS paper_chunks;
```

### ② · 출처별 청크

```cypher
MATCH (c:Chunk)
RETURN c.source AS source, count(c) AS chunks,
       count(c.embedding) AS with_vector
ORDER BY source;
```

| 화면 | 열을 읽는 순서 | 실습 DB |
|---|---|---|
| 첫 조회 | papers → with_abstract → paper_chunks | 2,204 → 146 → 146 |
| 두 번째 · internal | chunks → with_vector | 4 → 4 |
| 두 번째 · paper | chunks → with_vector | 146 → 146 |

논문 번호는 있어도 초록이 없으면 이번 검색에서 초록 문장을 찾을 수 없습니다. 전체 청크에는 실습용 사내 문서가 네 건 더 들어갑니다. [다음으로 색인 상태 확인](index.md)
