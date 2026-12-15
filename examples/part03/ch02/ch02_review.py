"""촬영용 읽기 전용 요약. labs/bio-target-agent에서 실행합니다."""
import argparse
import json
import sys
from pathlib import Path


def read_json(name):
    path = Path("data") / name
    if not path.is_file():
        raise SystemExit(f"{path} 파일이 없습니다. 제공 프로젝트의 labs/bio-target-agent에서 실행하세요.")
    return json.loads(path.read_text(encoding="utf-8"))


def snapshot():
    doc = read_json("raw/opentargets/snapshot.json")
    release = doc["meta"]["dataVersion"]
    assoc = doc["disease"]["associatedTargets"]
    rows = assoc["rows"]
    targets = doc["targets"]
    print(f"release         {release['year']}.{release['month']}")
    print("disease        ", doc["disease"]["id"])
    print("source_total   ", assoc["count"])
    print("saved_rows     ", len(rows))
    print("symbol   rank    score")
    for rank, row in enumerate(rows, 1):
        symbol = row["target"]["approvedSymbol"]
        if symbol in targets:
            print(f"{symbol:<8} {rank:>4}   {row['score']:.4f}")
    inventory = read_json("processed/data_inventory.json")
    for key in ("papers_total", "papers_with_abstract"):
        print(f"{key:<21} {inventory[key]}")


def scope():
    doc = read_json("raw/opentargets/snapshot.json")
    rows = doc["disease"]["associatedTargets"]["rows"]
    symbols = {row["target"]["approvedSymbol"] for row in rows}
    print("symbol   saved_rows   targets")
    for symbol in ("EGFR", "LRRK2"):
        print(f"{symbol:<8} {str(symbol in symbols):<12} {symbol in doc['targets']}")


def tools():
    found = False
    for line in sys.stdin:
        if not line.strip():
            continue
        tool = json.loads(line)
        if tool["name"] == "query_open_targets_graphql":
            print(tool["name"])
            print("inputs:", ", ".join(tool["input_schema"]["properties"]))
            found = True
    if not found:
        raise SystemExit("도구 목록을 확인할 수 없습니다. 공식 조회 기록을 참고하세요.")


if __name__ == "__main__":
    modes = {"snapshot": snapshot, "scope": scope, "tools": tools}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=modes)
    modes[parser.parse_args().mode]()
