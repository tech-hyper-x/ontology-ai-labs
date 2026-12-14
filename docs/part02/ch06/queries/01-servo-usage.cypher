// CQ-02 · 서보가 로버 한 대에 몇 개 들어가는지 확인합니다.
// 1. Neo4j Browser에서 3행만 복사해 실행합니다.
:params {revision: '6b2c5a9', part: '2000-0025-0002'}

// 2. 같은 탭에서 6행 MATCH부터 마지막 ORDER BY까지 모두 복사해 한 번에 실행합니다.
MATCH (v:Revision)
WHERE ($revision IS NULL AND v.is_latest) OR v.revision_id = $revision
WITH v
MATCH (part:Part) WHERE part.part_id = $part OR part.sku = $part
MATCH (a:Assembly)-[:HAS_BOM_LINE]->(l:BOMLine {revision_id: v.revision_id})-[:REFERS_TO]->(part)
RETURN v.revision_id AS revision, part.sku AS sku, a.name AS assembly, l.raw_qty_text AS raw_qty,
       l.pack_size AS pack_size, l.qty_each_text AS qty_each, l.multiplier AS multiplier, l.unit AS unit,
       l.source_ref AS source_ref
ORDER BY assembly
