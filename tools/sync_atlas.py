#!/usr/bin/env python3
"""Generate browser classic JS from the canonical research catalogue.
No third-party packages; works offline, reproducible output.
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'atlas/phenomena.json'
TARGET = ROOT / 'app/assets/atlas-seed.js'


def payload() -> str:
    data = json.loads(SOURCE.read_text(encoding='utf-8'))
    keys = ('id', 'name', 'domain', 'readiness', 'evidence_status')
    rows = [{k: item[k] for k in keys} for item in data['phenomena']]
    return '/* GENERATED from ../../atlas/phenomena.json — do not edit manually. */\nwindow.LIMEN_ATLAS=' + json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + ';\n'


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true', help='fail if generated browser index differs')
    a = p.parse_args()
    expected = payload()
    if a.check:
        if not TARGET.exists() or TARGET.read_text(encoding='utf-8') != expected:
            raise SystemExit('OUT OF SYNC: run python3 tools/sync_atlas.py')
        print('Atlas browser index: in sync')
    else:
        TARGET.write_text(expected, encoding='utf-8')
        print(f'Wrote {TARGET.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
