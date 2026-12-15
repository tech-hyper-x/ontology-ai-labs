UNWIND [
  {id:'CLM-003', expected:'KRAS'},
  {id:'CLM-004', expected:'EGFR'},
  {id:'CLM-006', expected:'MET'}
] AS item
OPTIONAL MATCH (c:Claim {claim_id:item.id})-[:CITES]->(e:Evidence)
OPTIONAL MATCH (t:Target)-[:HAS_ASSOCIATION]->(a:Association)-[:SUPPORTED_BY]->(e)
OPTIONAL MATCH (a)-[:FOR_DISEASE]->(d:Disease)
RETURN DISTINCT item.id AS claim, item.expected AS expected,
       e IS NOT NULL AS cited, t.symbol AS linked, d.mondo_id AS disease
ORDER BY claim;
