"""CSV 참조 계산과 배포 Golden Set을 대조한다. --raw는 기존 상세 출력."""
from collections import Counter
import argparse
import importlib.util
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[3]
LAB = ROOT / 'labs/mfg-bom-agent'

if __name__ == '__main__':
    spec = importlib.util.spec_from_file_location('ch08_build_golden', LAB / 'scripts/build_golden.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    saved = yaml.safe_load((LAB / 'data/golden/golden_set.yaml').read_text(encoding='utf-8'))
    rebuilt = mod.build()  # main()은 호출하지 않아 파일을 덮어쓰지 않는다.
    if rebuilt != saved['items']:
        raise SystemExit('참조 계산과 배포 문항이 다릅니다. 버전·조건을 확인하세요.')

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--raw', action='store_true', help='기준 답의 전체 필드 표시')
    raw = parser.parse_args().raw
    counts = Counter(i['category'] for i in rebuilt)
    examples = {'G01': '서보 수량', 'G16': '모터 단가 인상', 'G36': '설계 변경'}
    if raw:
        print('일치:', len(rebuilt), '문항', dict(counts))
        print('Golden', saved['version'], '/ snapshot', saved['snapshot'])
    else:
        print(f"기준 답 {len(rebuilt)}문항 일치    Golden {saved['version']}  /  snapshot {saved['snapshot']}")
        print('  |  '.join(f"{k.replace('Revision · ECN', '변경 이력')} {v}" for k,v in counts.items()))
        print()
        print('문항  검산 항목         생산 대수       기준 답    증감 방향')
        print('-' * 60)
    for item in rebuilt:
        key = item['id']
        if key not in examples:
            continue
        exp = item['expected']
        if raw:
            print(key, exp)
            continue
        label = examples[key]
        padding = 16 - len(label) * 2 + label.count(' ')
        amount = exp['value']
        unit = '개' if exp['unit'] == 'ea' else ' ' + exp['unit']
        direction = {'increase': '증가', 'decrease': '감소'}.get(exp.get('direction'), '-')
        print(f"{key}   {label}{' ' * padding}{exp['units']:>8}대{amount:>{14 - (2 if unit == '개' else len(unit))}}{unit}    {direction}")
