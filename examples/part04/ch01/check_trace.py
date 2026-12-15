"""325~334장 공개 실습. Python 표준 라이브러리로 발췌본과 계보표를 대조합니다."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(rows, lineage):
    if [r["source_line"] for r in rows] != [1, 41, 42, 48, 49]:
        raise ValueError("실행 시작, 요청, 응답, 검토, 종료의 원본 행을 확인하세요.")
    first, req, res, review, end = rows
    if len({r["run_id"] for r in rows}) != 1 or len({r["event_id"] for r in rows}) != len(rows):
        raise ValueError("실행 번호와 이벤트 번호를 확인하세요.")
    if (req["event"], res["event"]) != ("tool_started", "tool_finished"):
        raise ValueError("요청과 응답의 순서를 확인하세요.")
    if req["call_id"] != res["call_id"] or req["tool"] != res["tool"]:
        raise ValueError("요청과 응답의 호출 번호와 도구가 일치해야 합니다.")
    c = first["conditions"]
    symbol, score = res["summary"].split(" · ")[0].split()
    if symbol not in req["inputs"]["targets"] or req["inputs"]["policy"] != c["policy"]:
        raise ValueError("후보와 정책이 실행 조건과 다릅니다.")
    expected = [symbol, score, c["release"], c["retrieved_at"], c["dataset_version"],
                req["inputs"]["policy"], req["tool"]]
    if lineage != expected:
        raise ValueError("계보표 2행을 발췌본의 1·41·42행과 대조하세요.")
    print("run_id", first["run_id"])
    print(41, req["call_id"], req["tool"], req["inputs"])
    print(42, res["call_id"], res["summary"])
    print(48, review["detail"])
    print(49, end["status"])
    print("계보표 2행 일치")


if __name__ == "__main__":
    with (HERE / "lineage-completed.csv").open(encoding="utf-8-sig", newline="") as f:
        _, completed = csv.reader(f)
    sample = (HERE / "audit-sample.jsonl").read_text(encoding="utf-8")
    check([json.loads(line) for line in sample.splitlines()], completed)
