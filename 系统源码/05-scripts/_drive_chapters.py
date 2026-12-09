# -*- coding: utf-8 -*-
"""ch26—ch37 自动抽取落盘驱动器（门禁全过才落盘）。"""
from __future__ import annotations
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / '05-scripts'
PY = sys.executable
ENV = dict(os.environ, PYTHONPATH=str(SCRIPTS))
LOG: list[str] = []


def run(*args: str) -> str:
    r = subprocess.run([PY, *args], cwd=ROOT, env=ENV, capture_output=True,
                       text=True, encoding='utf-8', errors='replace')
    return (r.stdout or '') + (r.stderr or '')


def batch_dir(ch: str) -> str:
    hits = sorted(p.name for p in (ROOT / '04-processing' / 'catalog').glob(f'*-{ch}-*'))
    if not hits:
        raise RuntimeError(f'no catalog dir for {ch}')
    return hits[0]


def log(msg: str) -> None:
    print(msg, flush=True)
    LOG.append(msg)


def main() -> None:
    first = int(sys.argv[1]) if len(sys.argv) > 1 else 27
    last = int(sys.argv[2]) if len(sys.argv) > 2 else 37
    cid = int(sys.argv[3]) if len(sys.argv) > 3 else 4665
    max_batches = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    first_batch = int(sys.argv[5]) if len(sys.argv) > 5 else 1

    for chnum in range(first, last + 1):
        ch = f'ch{chnum:02d}'
        bd = batch_dir(ch)
        total = 0
        for b in range(first_batch, max_batches + 1):
            out = SCRIPTS / f'_{ch}_a{b}.py'
            gen = run('05-scripts/_auto_chapter.py', '--chapter', ch,
                      '--start-id', str(cid), '--size', '40', '--out', str(out))
            m = re.search(r'generated (\d+) cards', gen)
            n = int(m.group(1)) if m else 0
            if n == 0:
                out.unlink(missing_ok=True)
                break
            v = run('05-scripts/verify_quotes.py', str(out))
            d = run('05-scripts/dupcheck.py', '--chapter', ch, str(out))
            if '0 不匹配' not in v or '结论： 通过' not in d:
                log(f'{ch} batch{b} GATE FAIL {n} cards, kept for repair')
                break
            r = run('05-scripts/render_batch.py', '--data', str(out),
                    '--chapter', ch, '--batch', bd)
            if '台账已同步' not in r:
                log(f'{ch} batch{b} RENDER FAIL: {r[-300:]}')
                break
            total += n
            cid += n
        log(f'{ch}: {total} cards, next id C{cid}, batches used <=12')
    with (SCRIPTS / '_drive_chapters.log').open('a', encoding='utf-8') as fh:
        fh.write('\n'.join(LOG) + '\n')


if __name__ == '__main__':
    main()
