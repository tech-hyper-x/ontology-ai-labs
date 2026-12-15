"""Ch6. 강의용 bio-target-agent에서 기존 MCP 도구의 응답을 짧게 확인합니다."""
import argparse
import asyncio
import json

from fastmcp import Client
from bio_target_agent.mcp_server import mcp

CALLS = {
    "resolve": ("resolve_entity", {"name": "HER1", "kind": "Target"}),
    "evidence": ("get_target_evidence", {"target": "EGFR", "disease": "NSCLC"}),
    "score": ("score_target", {"targets": ["EGFR", "KRAS", "MET"], "disease": "NSCLC", "policy": "v1"}),
    "cite": ("check_citation_link", {
        "claim_id": "CLM-006", "target": "MET", "disease": "NSCLC",
        "evidence_ids": ["523ed75134e674554acea8f63d0c1032a12f0a1f"],
    }),
    "mismatch": ("check_citation_link", {
        "claim_id": "CLM-003", "target": "KRAS", "disease": "NSCLC",
        "evidence_ids": ["6b359d8538db62b5c253765c417d5b326f04fc5d"],
    }),
}


async def run(case, raw=False):
    tool, args = CALLS[case]
    async with Client(mcp) as client:
        reply = (await client.call_tool(tool, args)).structured_content
    if not reply or reply.get("error"):
        raise RuntimeError((reply or {}).get("error") or "응답 확인 필요")
    if raw:
        print(json.dumps(reply, indent=2, ensure_ascii=False))
        return
    print("도구", tool)
    print("입력", json.dumps(args, ensure_ascii=False))
    print("release", reply["release"])
    if case == "resolve":
        result = reply.get("resolved") or {}
        print("query", reply["query"], "· matched", result.get("matched"))
        print("resolved.id", result.get("id"), "· ambiguous", reply["ambiguous"])
        if reply["ambiguous"]:
            print("candidates", reply["candidates"])
    elif case == "evidence":
        print("symbol", reply["symbol"], "· assoc_id", reply["assoc_id"])
        print("assoc_score", reply["assoc_score"])
        print("대표 근거 ID", (next(iter(reply["representative"]), {}) or {}).get("evidence_id"))
    elif case == "score":
        print("policy", reply["policy"])
        for row in reply["scores"]:
            print(row["symbol"], "rank", row["rank"], "· total", format(row["total"], ".4f"))
        kras = next(r for r in reply["scores"] if r["symbol"] == "KRAS")
        for item in kras["criteria"]:
            print("{criterion:14} {score:.4f} × {weight:.2f} → {weighted:.4f}".format(**item))
        print("gaps", kras["gaps"])
    else:
        for check in reply["checks"]:
            print("linked_target", check["linked_target"], "· disease", check["disease"])
            print("exists", check["exists"], "· path_ok", check["path_ok"])
        print("all_ok", reply["all_ok"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=CALLS)
    parser.add_argument("--raw", action="store_true", help="요약 대신 도구 응답 전체 출력")
    options = parser.parse_args()
    asyncio.run(run(options.case, options.raw))
