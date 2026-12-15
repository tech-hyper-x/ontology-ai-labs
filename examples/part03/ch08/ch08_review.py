"""Read only the saved Ch8 evaluation. No database or API calls."""
import argparse
import ast
import csv
from pathlib import Path
from statistics import mean

import yaml


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main(view):
    root = Path(__file__).resolve().parent
    if (root / "results-sample.csv").exists():
        results = rows(root / "results-sample.csv")
        cases = root / "criteria.yaml"
        reviews = rows(root / "review-status.csv")
    else:
        app = root.parent
        results = rows(app / "outputs/eval/20261031-160101-fixed_llm/results.csv")
        cases = app / "data/golden/evaluation_set.yaml"
        reviews = rows(app / "data/golden/semantic_review.csv")
    spec = {r["id"]: r for r in yaml.safe_load(cases.read_text(encoding="utf-8"))["items"]}

    def select(kind, metric):
        return [r for r in results if r["type"] == kind and r["metric"] == metric]

    def ratio(items):
        return f"{sum(r['passed'] == 'True' for r in items)}/{len(items)}"

    if view == "search":
        item = spec["R-G12C"]
        relevant = set(item["relevant"])
        for r in select("retrieval", "recall@5"):
            if r["item_id"] != item["id"]:
                continue
            papers = ast.literal_eval(r["detail"].split("상위 ", 1)[1])
            hits = len(relevant.intersection(papers))
            recall = hits / len(relevant)
            assert abs(recall - float(r["value"])) < 1e-8
            print(r["mode"].split("→")[0], "R-G12C")
            for rank, pmid in enumerate(papers, 1):
                label = next((s for s in ("relevant", "partial", "not_relevant")
                              if pmid in item[s]), "unjudged")
                print(rank, pmid, label)
            print(f"Recall@5 {hits}/{len(relevant)} = {recall:.2f}   passed={r['passed']}")
    elif view == "tools":
        rel, checks = select("relation", "exact"), select("tool_selection", "tools")
        print("관계 exact", ratio(rel))
        r = next(r for r in rel if r["item_id"] == "REL-ALIAS")
        print(r["item_id"], "별칭", len(spec[r["item_id"]]["inputs"]), "개", "passed", r["passed"])
        print("도구 tools", ratio(checks))
        r = next(r for r in checks if r["item_id"] == "TS-S1")
        print(r["item_id"], r["detail"], "passed", r["passed"])
    elif view == "paths":
        checks = select("citation", "path")
        print("문항      주장      기대경로  실제경로  판정일치   오류")
        for r in checks:
            q = spec[r["item_id"]]
            print(r['item_id'], q['claim_id'], str(q['expect_path_ok']).ljust(9),
                  r['value'].ljust(9), r['passed'].ljust(9), r['error_category'] or "—")
        print("기대 판정 일치", ratio(checks))
    else:
        for k in (1, 5):
            results_k = select("retrieval", f"recall@{k}")
            score = mean(float(r["value"]) for r in results_k)
            print(f"상위 {k}건  한 건 이상 {ratio(results_k)}  평균 재현율 {score:.3f}")
        done = sum(r["semantic_label"] != "not_reviewed" for r in reviews)
        print(f"의미 검토 {done}/{len(reviews)}행  미검토 {len(reviews)-done}행")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("view", choices=("search", "tools", "paths", "summary"))
    main(parser.parse_args().view)
