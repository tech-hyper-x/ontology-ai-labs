// 인용한 근거가 연결된 논문과 저장된 초록 끝부분
MATCH (c:Claim {claim_id:'CLM-006'})-[:CITES]->(e:Evidence)-[:FROM_SOURCE]->(p:Paper)
RETURN c.target AS target, p.pmid AS pmid, e.evidence_id AS evidence,
       right(p.abstract, 410) AS closing;
