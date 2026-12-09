# -*- coding: utf-8 -*-
"""用最新全库卡片重建银白星云图谱内嵌数据（不新增关系，只补节点）。"""
from __future__ import annotations
import json
import re
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SYS = ROOT / '系统源码'
UNITS = SYS / '03-knowledge' / 'units'
EVID = SYS / '03-knowledge' / 'evidence'
TEMPLATE = SYS / '05-scripts' / '_graph_template.html'
OLDJS = ROOT / 'docs' / 'data' / 'graph-data.js'

TYPE_COLOR = {
    'person': '#2E86AB', 'concept': '#E08A1E', 'work': '#A7B3C4',
    'institution': '#6A8CAF', 'publication': '#B07AA1', 'term': '#80BEB5',
    'event': '#D98282', 'building': '#7A8CA5', 'procedure': '#93A9A0',
    'polity': '#C49B72', 'culture': '#9E86B8', 'place': '#8FAF8A',
    'civilization': '#C7A86B', 'family': '#B69292', 'archive': '#8D9AA8',
}
TYPE_DIR = {
    'person': 'persons', 'family': 'families', 'institution': 'institutions',
    'polity': 'polities', 'civilization': 'civilizations', 'culture': 'cultures',
    'place': 'places', 'building': 'buildings', 'work': 'works',
    'publication': 'publications', 'archive': 'archives', 'term': 'terms',
    'concept': 'concepts', 'event': 'events', 'procedure': 'procedures',
}


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding='utf-8')
    if not text.startswith('---'):
        return {}
    end = text.find('\n---', 3)
    if end < 0:
        return {}
    out = {}
    for line in text[3:end].splitlines():
        m = re.match(r'^([A-Za-z_]+):\s*(.*?)\s*$', line)
        if m:
            out[m.group(1)] = m.group(2).strip().strip('"\'')
    return out


def evidence_stats(slug: str, dirname: str) -> tuple[int, list[str]]:
    p = EVID / dirname / f'{slug}.md'
    if not p.exists():
        return 0, []
    text = p.read_text(encoding='utf-8')
    rows = [l for l in text.splitlines() if l.startswith('| evd-')]
    chs = []
    for l in rows:
        m = re.search(r'\| ch(\d+) L\d+ \|', l)
        if m:
            chs.append(f'ch{int(m.group(1)):02d}')
    return len(rows), sorted(set(chs))


def load_old() -> dict:
    """保留旧版类型配色与中文谓词名；边与状态改从最新 graph.json 读取。"""
    raw = OLDJS.read_text(encoding='utf-8')
    old = json.loads(raw[len('window.GRAPH='):].rstrip().rstrip(';'))
    graph = json.loads((SYS / '03-knowledge' / 'graph.json').read_text(encoding='utf-8'))
    label_by_key = {
        (e.get('s'), e.get('t'), e.get('p')): e.get('l', e.get('p'))
        for e in old.get('edges', [])
    }
    edges = []
    for e in graph.get('edges', []):
        s, t, p = e.get('source'), e.get('target'), e.get('label')
        edges.append({
            's': s, 't': t, 'p': p,
            'l': label_by_key.get((s, t, p), p),
            'st': e.get('status', 'pending'),
        })
    return {'edges': edges, 'types': old.get('types', {})}


def main() -> None:
    old = load_old()
    edges = [e for e in old['edges']]
    deg = Counter()
    for e in edges:
        deg[e['s']] += 1
        deg[e['t']] += 1
    nodes = []
    for p in UNITS.rglob('*.md'):
        fm = frontmatter(p)
        slug = p.stem
        typ = fm.get('type', 'concept')
        dirname = TYPE_DIR.get(typ, p.parent.name)
        nid = f'units/{dirname}/{slug}'
        ev, chs = evidence_stats(slug, dirname)
        h = int(hashlib_md5(nid), 16)
        x = round(60 + (h % 88000) / 100, 1)
        y = round(60 + ((h // 88000) % 64000) / 100, 1)
        d = deg.get(nid, 0)
        r = round(min(14.0, 4.0 + ev * 0.32 + d * 0.9), 1)
        nodes.append({
            'id': nid, 'x': x, 'y': y, 'hx': x, 'hy': y, 'r': r,
            't': fm.get('title', slug), 'ty': typ, 'd': d,
            'c': TYPE_COLOR.get(typ, '#8D9AA8'), 'ev': ev, 'ch': chs,
        })
    by_type = Counter(n['ty'] for n in nodes)
    connected = len(deg)
    adj = defaultdict(set)
    for e in edges:
        adj[e['s']].add(e['t'])
        adj[e['t']].add(e['s'])
    seen, comps = set(), []
    for nid in sorted(adj):
        if nid in seen:
            continue
        stack, comp = [nid], []
        seen.add(nid)
        while stack:
            cur = stack.pop()
            comp.append(cur)
            for nxt in adj.get(cur, ()):
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        comps.append(comp)
    largest = max((len(c) for c in comps), default=0)
    data = {
        'nodes': nodes,
        'edges': edges,
        'hulls': [],
        'types': old['types'],
        'meta': {
            'nodes': len(nodes), 'edges': len(edges), 'connected': connected,
            'components': len(comps), 'largest': largest, 'largest_comp': 0,
            'isolated': len(nodes) - connected,
            'generated': datetime.now().isoformat(timespec='seconds'),
        },
        'site': 'https://yudaoshan05-maker.github.io/world-design-history/',
    }
    html = TEMPLATE.read_text(encoding='utf-8')
    new_html, n = re.subn(r'window\.DATA=\{.*?\};</script>',
                          lambda m: 'window.DATA=' + json.dumps(data, ensure_ascii=False,
                                                                separators=(',', ':')) + ';</script>',
                          html, count=1, flags=re.S)
    assert n == 1, 'DATA block not found'
    for old_text, new_text in [
        ('7452 条知识元', '%d 条知识元' % len(nodes)),
        ('<b>7452</b><small>知识元</small>', '<b>%d</b><small>知识元</small>' % len(nodes)),
        ('<b>262</b><small>知识关系</small>', '<b>%d</b><small>知识关系</small>' % len(edges)),
        ('全部 7452 条知识元', '全部 %d 条知识元' % len(nodes)),
        ('<b id="visible-count">384</b>', '<b id="visible-count">%d</b>' % connected),
    ]:
        new_html = new_html.replace(old_text, new_text)
    TEMPLATE.write_text(new_html, encoding='utf-8')
    for target in (ROOT / '知识图谱.html', ROOT / 'docs' / 'knowledge-graph.html'):
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(new_html, encoding='utf-8')
    graphjs = {
        'meta': data['meta'], 'types': old['types'],
        'nodes': [{'id': n['id'], 'title': n['t'], 'type': n['ty'],
                   'color': n['c'], 'x': n['x'], 'y': n['y']} for n in nodes],
        'edges': edges,
    }
    OLDJS.write_text('window.GRAPH=' + json.dumps(graphjs, ensure_ascii=False,
                                                  separators=(',', ':')) + ';', encoding='utf-8')
    print(f"nodes={len(nodes)} edges={len(edges)} types={dict(by_type)}")


def hashlib_md5(s: str) -> str:
    import hashlib
    return hashlib.md5(s.encode('utf-8')).hexdigest()[:10]


if __name__ == '__main__':
    main()
