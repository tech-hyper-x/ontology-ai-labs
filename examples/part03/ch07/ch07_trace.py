"""Ch7 실습. 강의에서 지정한 실행 한 건을 원본 행 번호와 함께 읽습니다."""
import argparse
import json
from pathlib import Path

RUN = "160814-bbf90b"
LOG = Path("outputs/runs") / f"{RUN}.jsonl"


def show(view):
    rows = [json.loads(line) for line in LOG.read_text(encoding="utf-8").splitlines()]
    if len(rows) != 49 or any(r["run_id"] != RUN for r in rows):
        raise ValueError("강의용 실행 기록과 일치하는지 확인하세요.")
    print("run_id", RUN)
    if view == "plan":
        first = rows[0]
        print("01", first["mode"], first["conditions"]["release"], first["conditions"]["policy"])
        print("02", rows[1]["detail"])
        for i in (4, 6, 8, 10):
            print(f"{i:02}", rows[i - 1]["summary"])
    if view in ("calls", "pairs"):
        active = {}
        for i, r in enumerate(rows, 1):
            if r.get("tool") != "get_target_evidence":
                continue
            key = r["call_id"]
            name = r["agent"].split(":")[-1]
            if view == "calls":
                print(i, r["event"], key, name)
            if r["event"] == "tool_started":
                active[key] = (i, name)
            elif r["event"] == "tool_finished":
                start, owner = active.pop(key)
                if owner != name:
                    raise ValueError(key)
                if view == "pairs":
                    print(f"{key}   {start} → {i}   {r['summary']}")
        if active:
            raise ValueError("완료 기록이 없는 호출입니다.")
    if view == "score":
        a, b = rows[40:42]
        if a["call_id"] != b["call_id"] or a["tool"] != "score_target":
            raise ValueError("점수 호출 번호를 확인하세요.")
        print(41, a["call_id"], a["tool"], a["inputs"])
        print(42, b["call_id"], b["summary"])
        print(43, rows[42]["step"])
    if view == "review":
        for i in (46, 47, 48):
            r = rows[i - 1]
            print(i, r["step"], r["detail"])
        last = rows[48]
        print(49, last["status"], "rewrites", last["review"]["rewrites"],
              "removed", last["review"]["removed"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("view", choices=("plan", "calls", "pairs", "score", "review"))
    show(parser.parse_args().view)
