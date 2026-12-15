// 현재 그래프에 남은 노드와 관계를 읽기만 합니다.
MATCH (e:Evidence)
RETURN count(e) AS evidence,
       sum(COUNT { (e)-[:FROM_SOURCE]->(:Source) }) AS to_source,
       sum(COUNT { (e)-[:FROM_SOURCE]->(:Paper) }) AS to_paper;
