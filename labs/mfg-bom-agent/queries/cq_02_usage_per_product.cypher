// CQ-02 · 서보 예시. Neo4j Browser에서 다음 줄의 :params부터 복사해 먼저 실행합니다.
// :params {revision: '6b2c5a9', part: '2000-0025-0002'}
WITH v
MATCH (part:Part) WHERE part.part_id = $part OR part.sku = $part
MATCH (a:Assembly)-[:HAS_BOM_LINE]->(l:BOMLine {revision_id: v.revision_id})-[:REFERS_TO]->(part)
RETURN v.revision_id AS revision, part.sku AS sku, a.name AS assembly, l.raw_qty_text AS raw_qty,
       l.pack_size AS pack_size, l.qty_each_text AS qty_each, l.multiplier AS multiplier, l.unit AS unit,
       l.source_ref AS source_ref
ORDER BY assembly

// 앱은 WITH v 앞에 _revision.cypher를 자동으로 붙입니다. Browser에서는 3–9행만 실행하면 v가 없습니다.
// 판 선택을 포함한 전체 실행문은 docs/part02/ch06/queries/01-servo-usage.cypher에 있습니다.
// 수량과 배수를 곱해 한 대분을 구하는 계산은 bom_explode 도구가 맡습니다.
