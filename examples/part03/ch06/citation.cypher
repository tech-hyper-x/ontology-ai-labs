MATCH (c:Claim)-[:CITES]->(e:Evidence)<-[:SUPPORTED_BY]-(a:Association)
WHERE c.claim_id IN ['CLM-003', 'CLM-006']
MATCH (t:Target)-[:HAS_ASSOCIATION]->(a)-[:FOR_DISEASE]->(d:Disease)
RETURN DISTINCT c.claim_id AS claim, c.target AS expected,
       t.symbol AS linked, d.mondo_id AS disease
ORDER BY claim;
