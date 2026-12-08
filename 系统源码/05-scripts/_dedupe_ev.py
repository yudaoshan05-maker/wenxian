# -*- coding: utf-8 -*-
"""删除同卡内完全相同的证据三元组（保留首条）。用法：python _dedupe_ev.py <batch_file>"""
import io, re, sys

def main(p):
    s = io.open(p, encoding='utf-8').read()
    n = 0
    # 逐个证据列表块处理：证据行形如 ("field", "Lxx", "quote")，偶有跨行
    lines = s.split('\n')
    out = []
    seen = set()
    card_start = False
    for ln in lines:
        if re.match(r'\s*card\(', ln):
            seen.clear()
        m = re.match(r'\s*\(\s*"([a-z_]+)",\s*"(L\d+)",\s*"(.*)"\s*\)\s*[,)\]]', ln)
        if m:
            key = (m.group(1), m.group(2), m.group(3))
            if key in seen:
                n += 1
                continue
            seen.add(key)
        out.append(ln)
    io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
    print(p, '删除重复证据行', n)

if __name__ == '__main__':
    for p in sys.argv[1:]:
        main(p)
