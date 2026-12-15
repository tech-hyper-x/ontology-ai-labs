# 243장 · 근거 한 건에서 읽는 네 항목

[Ch3 실습 순서](README.md)

## 원본에서 읽을 값

제공 프로젝트의 `data/raw/opentargets/snapshot.json`에서 아래 id로 찾습니다. Open Targets 26.09의 EGFR · MONDO_0005233 자료 중 이 예시에 사용할 필드만 발췌했습니다. 수집일은 2026-10-26입니다.

```json
{
  "record": {
    "id": "048e2957de9143f53700a8f7197d8bf28f0dc098",
    "score": 1,
    "datatypeId": "clinical",
    "datasourceId": "clinical_precedence",
    "literature": ["35343187"]
  }
}
```

## 그래프에서 확인할 값

|원본|연결하거나 보관할 항목|확인할 값|
|---|---|---|
|id, score|Evidence의 식별자와 개별 점수|048e…c098, 1|
|datatypeId|HAS_TYPE → EvidenceType|Clinical|
|datasourceId + 릴리스|FROM_SOURCE → Source|clinical_precedence@26.09|
|literature|FROM_SOURCE → Paper|PMID 35343187|

이 발췌만으로는 그래프에 초록까지 들어갔는지 알 수 없습니다. [248장 조회](slide-220.md)에서 같은 근거의 PMID와 has_abstract를 확인합니다.
