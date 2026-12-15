"""Ch8: 구성한 교육용 응답을 기존 score로 채점. 실제 모델 실행 아님."""
import argparse
import json
import os
import sys
import unicodedata
from pathlib import Path
import yaml
from mfg_bom_agent.contracts.answer import AnswerResponse
from mfg_bom_agent.evaluation.scoring import score

ROOT = Path(__file__).resolve().parents[3]


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--cases', type=Path, default=ROOT / 'docs/part02/ch08/worksheets/score-cases.json')
    p.add_argument('--check', action='store_true', help='배포 사례의 예상 자동 판정 회귀 확인')
    p.add_argument('--raw', action='store_true', help='기존 사례별 JSON과 완료 문구 표시')
    a = p.parse_args()
    golden = yaml.safe_load((ROOT / 'labs/mfg-bom-agent/data/golden/golden_set.yaml').read_text(encoding='utf-8'))
    by_id = {i['id']: i for i in golden['items']}
    pack = json.loads(a.cases.read_text(encoding='utf-8'))
    results = []
    for c in pack['records']:
        r = score(by_id[c['id']], AnswerResponse.model_validate(c['response']))
        out = dict(case=c['case'], id=c['id'], source=c['source'], expected_auto=c['expected_auto'],
                   manual_review_required=c['manual_review_required'], **r)
        results.append(out)
        if a.raw:
            print(json.dumps(out, ensure_ascii=False, default=str))
        if a.check:
            for k, expected in c['expected_auto'].items():
                if r[k] != expected:
                    raise SystemExit(f"{c['case']} · {k} 불일치 (예상 {expected}, 실제 {r[k]})")
    if a.raw:
        print('교육용 응답 채점 완료. 자동 통과와 업무적 정답·근거 충실성은 따로 검토합니다.')
    else:
        show_results(results, a.check)


# 사례 이름만 번역한다. 판정과 오류 코드는 매번 실행한 score 결과를 사용한다.
LABELS = {
    'quantity_correct': '서보 수량 정상',
    'quantity_wrong_unit': '서보 단위 오류',
    'motor_wrong_value': '모터 금액 오류',
    'direction_wrong': '증감 방향 오류',
    'path_omitted': '조립품 누락',
    'doc_not_cited': '문서 인용 누락',
    'quantity_condition_gap': '생산 대수 불일치',
    'doc_path_only_gap': '문서 경로만 기재',
}


def pad(text, width):
    cells = sum(2 if unicodedata.east_asian_width(ch) in ('W', 'F') else 1 for ch in text)
    return text + ' ' * max(0, width - cells)


def show_results(rows, checked):
    color = sys.stdout.isatty() and 'NO_COLOR' not in os.environ and os.getenv('TERM') != 'dumb'

    def tint(text, code):
        return f'\033[{code}m{text}\033[0m' if color else text

    def verdict(value, width):
        if value is None:
            return '-'.ljust(width)
        return tint(str(value).lower().ljust(width), '32' if value else '1;31')

    print(f"교육용 응답 {len(rows)}건    도구 판정과 최종 답변 판정")
    print()
    print(f"{'문항  '}{pad('사례', 20)}{'tool_correct':<14}{'answer_correct':<16}오류 코드 / 검토")
    print('-' * 74)
    for row in rows:
        reason = row['reason'] or '-'
        if row['manual_review_required']:
            reason = tint('수동 검토' if reason == '-' else reason + ' / 수동 검토', '1;33')
        label = LABELS.get(row['case'], row['case'])
        print(f"{row['id']:<6}{pad(label, 20)}{verdict(row['tool_correct'], 14)}"
              f"{verdict(row['answer_correct'], 16)}{reason}")
    print()
    if checked:
        print(f"예상 판정 {len(rows)}건 일치  |  오답을 제대로 찾아낸 경우도 포함합니다.")
    else:
        print('true = 정답    false = 오답    수동 검토 = 조건과 근거를 직접 확인')
    print('교육용 응답 채점 완료  |  지난 시간의 출력 검사는 실행하지 않았습니다.')


if __name__ == '__main__':
    main()
