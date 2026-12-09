# -*- coding: utf-8 -*-
"""构建 GitHub Pages 在线站点（知识图谱 / 统计图表 / 索引 / 单元页）。
数据源：系统源码/03-knowledge 与 建设报告/，全部只读；生成物统一落在 docs/。
复现：cd 系统源码 && python 05-scripts/build_site.py
"""
import json, re, math, random, html, shutil, collections, datetime, os
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[2]
K = ROOT / '系统源码' / '03-knowledge'
DOCS = ROOT / 'docs'
DATA = DOCS / 'data'
REPORT = ROOT / '建设报告'
SITE = 'https://yudaoshan05-maker.github.io/world-design-history/'
SNAPSHOT = 'e6a6ec5'
# 固定站点模板时间戳：重复重建不会刷出 4000 个只有时间戳不同的 diff
NOW = '2026-12-08 17:49'

DIR2TYPE = {
    'persons': 'person', 'concepts': 'concept', 'works': 'work',
    'institutions': 'institution', 'publications': 'publication', 'terms': 'term',
    'events': 'event', 'buildings': 'building', 'procedures': 'procedure',
    'polities': 'polity', 'cultures': 'culture', 'places': 'place',
    'civilizations': 'civilization', 'families': 'family', 'archives': 'archive',
}
TYPE_ZH = {
    'person': '人物', 'concept': '概念', 'work': '作品/器物', 'institution': '机构',
    'publication': '文献', 'term': '术语', 'event': '事件', 'building': '建筑',
    'procedure': '工序', 'polity': '政治主体', 'culture': '文化', 'place': '地点',
    'civilization': '文明', 'family': '家族', 'archive': '档案',
}
TYPE_COLOR = {
    'person': '#2E86AB', 'concept': '#E08A1E', 'work': '#8B5FBF',
    'institution': '#17A2A2', 'publication': '#4E9A51', 'term': '#D9534F',
    'event': '#C2699B', 'building': '#7A8CA5', 'procedure': '#B8860B',
    'polity': '#5A6E9E', 'culture': '#3E9D8F', 'place': '#9B7E46',
    'civilization': '#6C7A89', 'family': '#A0522D', 'archive': '#556B2F',
}
NAV = [
    ('首页', 'index.html', 'home'),
    ('知识图谱', 'knowledge-graph.html', 'graph'),
    ('统计图表', 'charts.html', 'charts'),
    ('知识元索引', 'knowledge/index.html', 'index'),
    ('层级总览', 'knowledge/hierarchy/index.html', 'hierarchy'),
    ('概念表', 'concept-table.html', 'concept'),
    ('人物索引', 'person-index.html', 'person'),
    ('建设报告', 'report/index.html', 'report'),
]

def esc(s):
    return html.escape(str(s if s is not None else ''), quote=True)

def write(p, text):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding='utf-8')

def shell(title, body, base='', active=''):
    links = ''.join(
        '<a href="%s%s" class="%s">%s</a>' % (base, href, 'on' if key == active else '', label)
        for label, href, key in NAV)
    return ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s · 设计史论知识库</title>'
            '<link rel="stylesheet" href="%sassets/site.css"></head><body>'
            '<div class="topbar"><div class="brand">my-agent · 设计史论知识库</div>'
            '<nav>%s</nav></div><div class="wrap">%s'
            '<div class="footer">数据快照 Commit <code>%s</code> · 图谱与索引由 '
            '<code>系统源码/05-scripts/build_site.py</code> 于 %s 从 <code>系统源码/03-knowledge/</code> 只读生成 · '
            '主来源正文未随公开仓库发布，详见 <a href="%sreport/index.html">建设报告 4.3</a>。</div>'
            '</div></body></html>') % (esc(title), base, links, body, SNAPSHOT, NOW, base)

# ---------- 1. 读取卡片与证据 ----------
def parse_front(text):
    fm, body = {}, text
    if text.startswith('---'):
        end = text.find('\n---', 3)
        if end > 0:
            head, body = text[3:end], text[end + 4:]
            try:
                import yaml
                fm = yaml.safe_load(head) or {}
            except Exception:
                m = re.search(r'^title:\s*"?([^"\n]+)"?', head, re.M)
                if m: fm = {'title': m.group(1).strip()}
    return fm, body

EVD = re.compile(r'^\|\s*evd-', re.M)
CH = re.compile(r'ch(\d{2})\s+L')
CN = {'一':1,'二':2,'三':3,'四':4,'五':5,'六':6,'七':7,'八':8,'九':9,'十':10}

def cn_num(s):
    if s.isdigit(): return int(s)
    if s.startswith('十'): return 10 + (CN.get(s[1:], 0) if len(s) > 1 else 0)
    if '十' in s:
        a, b = s.split('十'); return CN.get(a, 0) * 10 + CN.get(b, 0)
    return CN.get(s, 0)

cards, evd_count_total = {}, 0
for d in sorted((K / 'units').iterdir()):
    if not d.is_dir() or d.name not in DIR2TYPE: continue
    for f in d.glob('*.md'):
        slug = f.stem
        uid = 'units/%s/%s' % (d.name, slug)
        fm, body = parse_front(f.read_text(encoding='utf-8', errors='replace'))
        ev_path = K / 'evidence' / d.name / (slug + '.md')
        ev_lines, chapters = [], []
        if ev_path.exists():
            txt = ev_path.read_text(encoding='utf-8', errors='replace')
            ev_lines = [l for l in txt.splitlines() if EVD.match(l)]
            chapters = sorted(set('ch%02d' % int(n) for n in CH.findall(txt)))
        if not chapters:
            cite = str(fm.get('sources', ''))
            m = re.search(r'第\s*([0-9零一二三四五六七八九十]+)\s*章', cite)
            if m: chapters = ['ch%02d' % cn_num(m.group(1))]
        evd_count_total += len(ev_lines)
        m = re.search(r'##\s*描述\s*\n+(.+?)(?:\n\n|\n##)', body, re.S)
        summary = re.sub(r'\*\*|`|\[[^\]]*\]', '', m.group(1)).strip().replace('\n', ' ') if m else ''
        cards[uid] = {
            'id': uid, 'dir': d.name, 'slug': slug,
            't': str(fm.get('title') or slug), 'en': str(fm.get('name_en') or ''),
            'ty': DIR2TYPE[d.name], 'ty_zh': TYPE_ZH[DIR2TYPE[d.name]],
            'st': str(fm.get('sub_type') or ''), 'status': str(fm.get('status') or 'active'),
            'ch': chapters, 'ev': len(ev_lines), 'ev_lines': ev_lines, 'body': body,
            'sum': summary[:160],
            'u': '%s/%s.html' % (d.name, slug),
        }

# ---------- 2. 图数据与力导向布局 ----------
gj = json.loads((K / 'graph.json').read_text(encoding='utf-8'))
rj = json.loads((K / 'relations.json').read_text(encoding='utf-8'))
label_zh = {}
for e in rj['edges']:
    label_zh.setdefault(e['predicate'], e.get('label', e['predicate']))
nodes = gj['nodes']
edges = [{'s': e['source'], 't': e['target'], 'p': e['label'],
          'l': label_zh.get(e['label'], e['label']), 'st': e.get('status', 'pending')}
         for e in gj['edges']]
adj = collections.defaultdict(set)
for e in edges:
    adj[e['s']].add(e['t']); adj[e['t']].add(e['s'])
deg = {n['id']: len(adj.get(n['id'], ())) for n in nodes}

parent = {n['id']: n['id'] for n in nodes}
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
for e in edges:
    a, b = find(e['s']), find(e['t'])
    if a != b: parent[b] = a
comp_members = collections.defaultdict(list)
for nid in adj: comp_members[find(nid)].append(nid)
comps = sorted(comp_members.values(), key=len, reverse=True)
comp_id = {}
for i, mem in enumerate(comps):
    for v in mem: comp_id[v] = i

def fr_layout(mem, iters=160, seed=7):
    random.seed(seed)
    if len(mem) == 1: return {mem[0]: [0.0, 0.0]}
    pos = {v: [random.uniform(-1, 1), random.uniform(-1, 1)] for v in mem}
    k = 1.0 / math.sqrt(len(mem))
    sub_edges = [(e['s'], e['t']) for e in edges if e['s'] in pos and e['t'] in pos]
    for step in range(iters):
        disp = {v: [0.0, 0.0] for v in mem}
        for i, v in enumerate(mem):
            for w in mem[i + 1:]:
                dx, dy = pos[v][0] - pos[w][0], pos[v][1] - pos[w][1]
                d = math.hypot(dx, dy) + 1e-6
                f = k * k / d
                disp[v][0] += dx / d * f; disp[v][1] += dy / d * f
                disp[w][0] -= dx / d * f; disp[w][1] -= dy / d * f
        for s, t in sub_edges:
            dx, dy = pos[s][0] - pos[t][0], pos[s][1] - pos[t][1]
            d = math.hypot(dx, dy) + 1e-6
            f = d * d / k
            disp[s][0] -= dx / d * f; disp[s][1] -= dy / d * f
            disp[t][0] += dx / d * f; disp[t][1] += dy / d * f
        temp = 0.16 * (1 - step / iters)
        for v in mem:
            dx, dy = disp[v]; d = math.hypot(dx, dy) + 1e-9
            lim = min(d, temp)
            pos[v][0] += dx / d * lim; pos[v][1] += dy / d * lim
    xs = [p[0] for p in pos.values()]; ys = [p[1] for p in pos.values()]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    scale = max(max(xs) - min(xs), max(ys) - min(ys), 1e-6)
    return {v: [(p[0] - cx) / scale * 2, (p[1] - cy) / scale * 2] for v, p in pos.items()}

layout, comp_meta = {}, []
cols = math.ceil(math.sqrt(len(comps))) or 1
for i, mem in enumerate(comps):
    q = fr_layout(mem)
    cx, cy = (i % cols) * 10.0, (i // cols) * 8.0
    for v, p in q.items(): layout[v] = [cx + p[0] * 3.4, cy + p[1] * 2.8]
    comp_meta.append({'id': i, 'size': len(mem), 'x': cx, 'y': cy})
isolated = [n['id'] for n in nodes if n['id'] not in adj]
max_x = max((p[0] for p in layout.values()), default=0) + 8
for i, nid in enumerate(isolated):
    layout[nid] = [max_x + (i % 60) * 1.25, (i // 60) * 1.25]

type_counts = collections.Counter(n['type'] for n in nodes)
types = {t: {'zh': TYPE_ZH.get(t, t), 'color': TYPE_COLOR.get(t, '#8A94A6'),
             'count': type_counts.get(t, 0)} for t in DIR2TYPE.values()}
gnodes = []
for n in nodes:
    c = cards.get(n['id'], {})
    gnodes.append({
        'id': n['id'], 't': c.get('t') or n.get('title', ''), 'ty': n['type'],
        'st': n.get('sub_type', ''), 'd': deg.get(n['id'], 0),
        'c': comp_id.get(n['id'], -1), 'ev': c.get('ev', 0), 'ch': c.get('ch', []),
        'status': n.get('status', ''), 'u': 'units/' + c.get('u', n['id'].split('/')[-1] + '.html'),
    })
meta = {
    'nodes': len(nodes), 'edges': len(edges), 'connected': len(adj),
    'components': len(comps), 'largest': len(comps[0]) if comps else 0,
    'largest_comp': 0, 'isolated': len(isolated), 'generated': rj.get('generated', ''),
}
DATA.mkdir(parents=True, exist_ok=True)
# GitHub Pages 默认走 Jekyll，会跳过下划线目录且拖慢 4000+ 静态页；.nojekyll 强制纯静态发布
(DOCS / '.nojekyll').write_text('', encoding='utf-8')
write(DATA / 'graph-data.js', 'window.GRAPH=' + json.dumps(
    {'meta': meta, 'types': types, 'nodes': gnodes, 'edges': edges,
     'layout': layout, 'components': comp_meta}, ensure_ascii=False, separators=(',', ':')) + ';\n')
units = [{k: v[k] for k in ('id', 't', 'en', 'ty', 'ty_zh', 'st', 'ch', 'ev', 'status', 'u', 'sum')}
         for v in cards.values()]
write(DATA / 'units-data.js', 'window.UNITS=' + json.dumps(
    units, ensure_ascii=False, separators=(',', ':')) + ';\nwindow.SITE_TYPES=' + json.dumps(
    {t: v['zh'] for t, v in types.items()}, ensure_ascii=False) + ';\n')

# ---------- 3. Markdown → HTML ----------
def inline(s):
    s = esc(s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    return s

FIGMAP = {
    '[[FIG1]]': ('图1_知识元类型分布.png', '图 1　知识元分类体系与实际分布（15 类）'),
    '[[FIG2]]': ('图2_章节密度.png', '图 2　章节知识元与逐字证据行密度（ch01—ch37）'),
    '[[FIG3]]': ('图3_核心关联子图.png', '图 3　核心关联子图：拉斯金—莫里斯工艺美术运动关系网络'),
}

def md2html(text, fig_base='figures/'):
    out, lines, i = [], text.splitlines(), 0
    while i < len(lines):
        l = lines[i].rstrip()
        if not l.strip(): i += 1; continue
        if l.strip() in FIGMAP:
            fn, cap = FIGMAP[l.strip()]
            out.append('<p><img class="chart-img" src="%s%s" alt="%s"></p><p class="figcap">%s</p>'
                       % (fig_base, quote(fn), esc(cap), esc(cap)))
            i += 1; continue
        m = re.match(r'^!\[([^\]]*)\]\(([^)]+)\)', l)
        if m:
            out.append('<p><img class="chart-img" src="%s%s" alt="%s"></p>'
                       % (fig_base, quote(Path(m.group(2)).name), esc(m.group(1))))
            i += 1; continue
        if l.startswith('```'):
            buf = []; i += 1
            while i < len(lines) and not lines[i].startswith('```'):
                buf.append(lines[i]); i += 1
            i += 1
            out.append('<pre><code>%s</code></pre>' % esc('\n'.join(buf)))
            continue
        m = re.match(r'^(#{1,4})\s+(.*)$', l)
        if m:
            out.append('<h%d>%s</h%d>' % (len(m.group(1)), inline(m.group(2)), len(m.group(1))))
            i += 1; continue
        if l.startswith('|') and l.endswith('|'):
            block = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                block.append(lines[i].strip()); i += 1
            rows = [[c.strip() for c in b.strip('|').split('|')] for b in block]
            rows = [r for r in rows if not all(re.fullmatch(r':?-{2,}:?', c or '') for c in r)]
            if rows:
                out.append('<table class="data"><thead><tr>' +
                           ''.join('<th>%s</th>' % inline(c) for c in rows[0]) + '</tr></thead><tbody>' +
                           ''.join('<tr>' + ''.join('<td>%s</td>' % inline(c) for c in r) + '</tr>' for r in rows[1:]) +
                           '</tbody></table>')
            continue
        if l.startswith('>'):
            buf = []
            while i < len(lines) and lines[i].startswith('>'):
                buf.append(lines[i].lstrip('> ').strip()); i += 1
            out.append('<blockquote>%s</blockquote>' % inline(' '.join(buf)))
            continue
        if re.match(r'^\s*[-*]\s+', l):
            buf = []
            while i < len(lines) and re.match(r'^\s*[-*]\s+', lines[i]):
                buf.append(re.sub(r'^\s*[-*]\s+', '', lines[i]).strip()); i += 1
            out.append('<ul>' + ''.join('<li>%s</li>' % inline(x) for x in buf) + '</ul>')
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#{1,4}\s|```|\||>|\s*[-*]\s|\[\[FIG)', lines[i]):
            buf.append(lines[i].strip()); i += 1
        out.append('<p>%s</p>' % inline(' '.join(buf)))
    return '\n'.join(out)

# ---------- 4. 复制静态资源 ----------
(DOCS / 'figures').mkdir(parents=True, exist_ok=True)
for p in (REPORT / 'figures').glob('*.png'):
    shutil.copy2(p, DOCS / 'figures' / p.name)
docx = REPORT / '《设计史论》任务一_知识库建设报告.docx'
if docx.exists():
    (DOCS / 'report').mkdir(parents=True, exist_ok=True)
    shutil.copy2(docx, DOCS / 'report' / docx.name)
fig_files = sorted(p.name for p in (DOCS / 'figures').glob('*.png'))
N_CARDS = len(cards)
N_UNIQUE = len({c['slug'] for c in cards.values()})
N_EVID = evd_count_total
N_EDGES = len(edges)
N_CONNECTED = len(adj)
N_COMPS = len(comps)
N_LARGEST = meta['largest']
N_SUPPORTED = sum(1 for e in edges if e.get('st') == 'supported')

# ---------- 5. 页面 ----------
def entry_table():
    rows = [
        ('知识库首页', '', '规模看板、在线入口、3 张统计图与复现命令'),
        ('知识图谱', 'knowledge-graph.html', '%d 节点 / %d 边银白星云交互图谱：星球按类型分彩、拖动松手回弹、自转、双指缩放、章节导航、名称搜索、点击星球看详情与关系、图谱解说朗读' % (N_CARDS, N_EDGES)),
        ('统计图表', 'charts.html', '3 张 300 dpi 图 + 类型分布、章节密度条形图'),
        ('知识元索引', 'knowledge/', '%d 个知识元，按类型 / 章节 / 子类型筛选' % N_CARDS),
        ('概念表', 'concept-table.html', 'concept 类知识元专表'),
        ('层级总览', 'knowledge/hierarchy/', '15 类 → 受控子类型 → 数量'),
        ('人物索引', 'person-index.html', 'person 类知识元专表'),
        ('建设报告', 'report/', '任务一报告在线版 + Word 下载'),
    ]
    body = ''.join('<tr><td><b>%s</b></td><td><a href="%s">%s%s</a></td><td>%s</td></tr>'
                   % (n, (u or 'index.html'), SITE, u, d) for n, u, d in rows)
    return ('<table class="data"><thead><tr><th>入口</th><th>地址</th><th>内容</th></tr></thead>'
            '<tbody>' + body + '</tbody></table>')

kpis = [(str(N_CARDS), '知识元卡片'), (str(N_EVID), '逐字证据行'), (str(N_EDGES), '知识关系边'),
        ('15', '实体类型'), ('44', '正向谓词'), ('37', '已落盘章节'),
        (str(N_CONNECTED), '有边节点'), (str(N_COMPS), '连通分量')]
kpi_html = ''.join('<div class="kpi"><b>%s</b><span>%s</span></div>' % x for x in kpis)
fig_html = ''.join('<h3>%s</h3><p><a href="figures/%s"><img class="chart-img" src="figures/%s" alt="%s"></a></p>'
                   % (esc(n), quote(f), quote(f), esc(n))
                   for n, f in zip(['图 1　知识元类型分布', '图 2　章节密度', '图 3　核心关联子图'], fig_files))
home = ('<div class="hero"><h1>《设计史论》专题知识库 · my-agent</h1>'
        '<p>马格林《世界设计史》所载设计史论知识元的知识库化（ch01—ch37）</p>'
        '<p class="sub">验证个案：1918—1939 年欧洲设计现代性的制度分流（魏玛德国 / 法国 / 英国）　·　数据快照 2026-12-08</p></div>'
        '<div class="kpi-grid">' + kpi_html + '</div>'
        '<div class="card"><h2>在线入口（GitHub Pages）</h2>' + entry_table() +
        '<p class="hint">单元页格式：<code>units/&lt;type&gt;/&lt;id&gt;.html</code>，例如 '
        '<a href="units/concepts/art-deco-style.html">units/concepts/art-deco-style.html</a>。'
        '全部 %d 个知识元均有独立单元页，含描述、逐字证据表与关联关系。</p></div>' % N_CARDS +
        '<div class="card"><h2>核心结构可视化</h2>' + ''.join(
            '<h3>%s</h3><p><a href="%s"><img class="chart-img" src="%s" alt="%s"></a></p>'
            % (esc(n), 'knowledge-graph.html' if i == 2 else 'charts.html', 'figures/' + quote(f), esc(n))
            for i, (n, f) in enumerate(zip(['图 1　15 类知识元分布', '图 2　ch01—ch37 密度', '图 3　最大连通分量局部关系网络'], fig_files))
        ) + '<p><a class="badge" href="knowledge-graph.html">打开交互式知识图谱 →</a></p></div>'
        '<div class="card"><h2>数据与口径</h2><div class="callout">本库为单来源知识库：同书不同章不算独立第二来源。'
        '关系边覆盖 ch01—ch37；%d 条边中 supported %d / pending %d。'
        '机器校验基线：错误 0 · 警告 6，均为已登记的预期项，详见建设报告 4.4、4.6。</div>' % (N_EDGES, N_SUPPORTED, N_EDGES - N_SUPPORTED) +
        '<h3>复现命令</h3><pre><code>cd 系统源码\n'
        'find 03-knowledge/units -name "*.md" | wc -l\n'
        'grep -rh "^| evd-" 03-knowledge/evidence/ | wc -l\n'
        'PYTHONPATH=05-scripts python 05-scripts/graph.py\n'
        'PYTHONPATH=05-scripts python 05-scripts/validate.py\n'
        'python 05-scripts/build_site.py</code></pre>'
        '<p class="hint">主来源 37 章 OCR 正文未随公开仓库发布（依据 <code>registry.yml</code> 的 rights_note），'
        '仓库保留来源登记、章节行数清单与全部逐字短引证据行。</p></div>')
write(DOCS / 'index.html', shell('知识库首页', home, '', 'home'))

graph_page = ('<div class="crumb"><a href="index.html">首页</a> / 知识图谱</div>'
  '<div class="card" style="padding-bottom:12px"><h2>知识图谱与关联可视化</h2>'
  '<p class="hint">数据来自 <code>系统源码/03-knowledge/graph.json</code>（%d 节点 / %d 边），由 ' % (N_CARDS, N_EDGES) +
  '<code>系统源码/05-scripts/graph.py</code> 归一、<code>build_site.py</code> 预布局。'
  '节点按 15 类着色、大小按关联度；滚轮缩放、拖拽平移、点击节点查看详情与关系谓词。'
  '默认仅显示有边的 %d 个节点，可在上方切换视图。</p>' % N_CONNECTED +
  '<div class="tabs"><button data-tab="graph" class="active">图谱视图</button>'
  '<button data-tab="table">关系表（%d 条）</button></div></div>' % N_EDGES +
  '<div id="tab-graph">'
  '<div class="card" style="padding-bottom:14px"><div class="controls">'
  '<button data-mode="connected" class="active">关系网络（%d）</button>' % N_CONNECTED +
  '<button data-mode="largest" class="ghost">最大连通分量（%d）</button>' % meta['largest'] +
  '<button data-mode="all" class="ghost">全部节点（%d，含孤立点）</button>' % N_CARDS +
  '<button id="btn-reset" class="ghost">重置视图</button>'
  '<button id="btn-labels" class="ghost">节点标签</button>'
  '<input id="q" placeholder="搜索知识元标题或 slug"><span id="q-info" class="hint"></span></div>'
  '<div id="legend" style="margin:8px 0 2px"></div>'
  '<p class="hint">灰色连线为关系边（悬停可见谓词）；点击图例可隐藏该类节点；'
  '「最大连通分量」即报告图 3 所对应的拉斯金—莫里斯工艺美术运动关系网络。</p></div>'
  '<div class="graph-layout"><div id="graph-wrap"><svg id="graph-svg"></svg></div>'
  '<div id="detail"><h3>节点详情</h3><p class="hint">点击任意节点查看标题、类型、证据行数、章节与全部关联关系。</p></div></div></div>'
  '<div id="tab-table" class="card hidden"><h2>关系表（%d 条）</h2>' % N_EDGES +
  '<div class="controls"><input id="rel-q" placeholder="筛选谓词 / 知识元"><span class="hint">显示 <b id="rel-count"></b> 条</span></div>'
  '<table class="data"><thead><tr><th>谓词</th><th>谓词 id</th><th>主语</th><th>宾语</th><th>门禁</th></tr></thead>'
  '<tbody id="rel-body"></tbody></table>'
  '<p class="hint">该表与 <code>系统源码/03-knowledge/relations.json</code> 一致；仓库里的 '
  '<code>系统源码/03-knowledge/graph.html</code> 是同一份数据的静态表格版本，不是图形化图谱。</p></div>'
  '<script src="data/graph-data.js"></script><script src="assets/graph-viewer.js"></script>')
# 知识图谱页改由 build_graph_net.py 生成（自包含单文件、可交互），此处不写旧版依赖外部 JS 的页面

by_type = collections.Counter(c['ty'] for c in cards.values())
by_ch = collections.Counter((c['ch'][0] if c['ch'] else '未标') for c in cards.values())
def bars(counter, limit=None, width=560):
    items = sorted(counter.items(), key=lambda x: (-x[1], x[0]))
    if limit: items = items[:limit]
    mx = max((v for _, v in items), default=1)
    return ''.join('<div class="bar-row"><span class="lbl">%s</span>'
                   '<span class="bar" style="width:%dpx"></span><span class="val">%d</span></div>'
                   % (esc(k), max(2, int(v / mx * width)), v) for k, v in items)
charts = ('<div class="crumb"><a href="index.html">首页</a> / 统计图表</div>'
  '<div class="card"><h2>量化成果</h2><table class="data"><thead><tr><th>指标</th><th>数值</th><th>口径</th></tr></thead><tbody>'
  '<tr><td>知识元</td><td><b>%d</b> 个卡片文件 / %d 唯一 slug</td><td><code>系统源码/03-knowledge/units/</code></td></tr>' % (N_CARDS, N_UNIQUE) +
  '<tr><td>逐字证据行</td><td><b>%d</b> 条</td><td><code>系统源码/03-knowledge/evidence/</code> 9 列表，含 <code>chNN L行号</code></td></tr>' % N_EVID +
  '<tr><td>知识关系</td><td><b>%d</b> 条边</td><td><code>relations.json</code>；supported %d / pending %d</td></tr>' % (N_EDGES, N_SUPPORTED, N_EDGES - N_SUPPORTED) +
  '<tr><td>有边节点 / 连通分量</td><td>%d / %d</td><td>最大分量 %d 节点</td></tr>' % (N_CONNECTED, N_COMPS, N_LARGEST) +
  '<tr><td>分类体系 / 谓词</td><td>15 类 / 44 个正向谓词</td><td><code>01-rules/type-rules.yml</code>、<code>predicates.yml</code></td></tr>'
  '<tr><td>覆盖章节</td><td>37 章（ch01—ch37）</td><td>均已落盘，可用复现命令核算</td></tr>'
  '</tbody></table></div>'
  '<div class="card"><h2>15 类知识元分布</h2>' + bars(collections.Counter({TYPE_ZH.get(k, k): v for k, v in by_type.items()})) + '</div>'
  '<div class="card"><h2>章节密度（按知识元主章节）</h2>' + bars(by_ch) + '</div>')
for n, f in zip(['图 1　知识元类型分布与占比', '图 2　ch01—ch37 知识元与证据行密度', '图 3　最大连通分量局部关系网络'], fig_files):
    charts += ('<div class="card"><h2>%s</h2><p><a href="figures/%s"><img class="chart-img" src="figures/%s" alt="%s"></a></p>'
               '<p class="figcap">%s · 300 dpi PNG，源文件见仓库 <code>建设报告/figures/</code></p></div>'
               % (esc(n), quote(f), quote(f), esc(n), esc(n)))
write(DOCS / 'charts.html', shell('统计图表', charts, '', 'charts'))

TABLE_HTML = ('<div class="crumb"><a href="%sindex.html">首页</a> / %s</div>'
  '<div class="card"><h2>%s</h2><p class="hint">%s</p>'
  '<div class="controls"><input id="q" placeholder="搜索标题 / slug / 英文名">'
  '<select id="ty"></select><select id="ch"></select><select id="st"></select>'
  '<button id="clear" class="ghost">清除筛选</button></div>'
  '<div id="count" class="hint"></div>'
  '<table class="data"><thead><tr><th>知识元</th><th>类型</th><th>子类型</th><th>章节</th>'
  '<th style="text-align:right">证据行</th><th>slug</th></tr></thead><tbody id="rows"></tbody></table>'
  '<div class="pager" id="pager"></div></div>'
  '<script>window.TABLE_CFG=%s;</script>'
  '<script src="%sdata/units-data.js"></script><script src="%sassets/table.js"></script>')
write(DOCS / 'knowledge' / 'index.html', shell('知识元索引', TABLE_HTML % (
    '../', '知识元索引', '知识元索引（%d）' % N_CARDS,
    '按类型 / 章节 / 子类型筛选，默认按证据行数降序；点击标题进入单元页。',
    json.dumps({'base': '../units/'}, ensure_ascii=False), '../', '../'), '../', 'index'))
write(DOCS / 'concept-table.html', shell('概念表', TABLE_HTML % (
    '', '概念表', '概念表（concept 类）',
    '概念、观念、风格、理论等 concept 类知识元专表；共 %d 条。点击标题进入单元页。' % by_type.get('concept', 0),
    json.dumps({'base': 'units/', 'type': 'concept'}, ensure_ascii=False), '', ''), '', 'concept'))
write(DOCS / 'person-index.html', shell('人物索引', TABLE_HTML % (
    '', '人物索引', '人物索引（person 类）',
    '设计师、批评家、机构人物等 person 类知识元专表；共 %d 条。' % by_type.get('person', 0),
    json.dumps({'base': 'units/', 'type': 'person'}, ensure_ascii=False), '', ''), '', 'person'))

sub_counts = collections.Counter((c['ty'], c['st']) for c in cards.values())
hrows = ''
for ty in sorted(by_type, key=lambda x: -by_type[x]):
    subs = sorted([(s, n) for (t, s), n in sub_counts.items() if t == ty], key=lambda x: -x[1])
    for j, (s, n) in enumerate(subs):
        hrows += ('<tr><td>%s</td><td><a href="../index.html?type=%s">%s <span class="badge">%s</span></a></td>'
                  '<td><a href="../index.html?type=%s&amp;sub=%s">%s</a></td><td style="text-align:right">%d</td></tr>'
                  % (TYPE_ZH.get(ty, ty) if j == 0 else '', esc(ty), TYPE_ZH.get(ty, ty), ty,
                     esc(ty), quote(esc(s)), esc(s or '（未标）'), n))
hier = ('<div class="crumb"><a href="../../index.html">首页</a> / 层级总览</div>'
  '<div class="card"><h2>分类层级：15 类 → 受控子类型</h2>'
  '<p class="hint">类型与子类型取自 <code>01-rules/type-rules.yml</code> 的受控组；'
  '点击类型或子类型可跳到知识元索引并自动筛选。共 %d 类、%d 个「类型 × 子类型」组合。</p>'
  '<table class="data"><thead><tr><th>实体类型</th><th>类型代码</th><th>受控子类型</th><th style="text-align:right">知识元数</th></tr></thead>'
  '<tbody>%s</tbody></table></div>' % (len(by_type), len(sub_counts), hrows))
write(DOCS / 'knowledge' / 'hierarchy' / 'index.html', shell('层级总览', hier, '../../', 'hierarchy'))

md_text = (REPORT / '知识库建设报告.md').read_text(encoding='utf-8')
rep = ('<div class="crumb"><a href="../index.html">首页</a> / 建设报告</div>'
  '<div class="card"><h2>《设计史论知识库建设报告》· 在线版</h2>'
  '<p class="hint">纸面正式稿：<a href="%s">下载 Word（.docx）</a>　·　'
  '同源纯文本：<code>建设报告/知识库建设报告.md</code></p></div>'
  '<div class="card unit-body">%s</div>' % (quote(docx.name), md2html(md_text, '../figures/')))
write(DOCS / 'report' / 'index.html', shell('建设报告', rep, '../', 'report'))

# ---------- 6. 单元页 ----------
rel_by_node = collections.defaultdict(list)
for e in edges:
    rel_by_node[e['s']].append((e, e['t']))
    rel_by_node[e['t']].append((e, e['s']))

def evd_table(ev_lines):
    if not ev_lines: return '<p class="hint">该知识元无证据行（书目级卡或证据缺口，见各章 *-evidence-gaps.md）。</p>'
    head = ['evidence_id', 'ku_id', 'field', 'source_id', 'source_span', 'original_quote',
            'claim_scope', 'independence_group', 'accessed_date']
    body = ''
    for l in ev_lines:
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        body += '<tr>' + ''.join('<td>%s</td>' % esc(c) for c in cells[:9]) + '</tr>'
    return ('<table class="data"><thead><tr>' + ''.join('<th>%s</th>' % h for h in head)
            + '</tr></thead><tbody>' + body + '</tbody></table>')

for c in cards.values():
    rels = rel_by_node.get(c['id'], [])
    rel_html = ''
    if rels:
        rel_html = '<ul>' + ''.join(
            '<li>%s → <a href="../%s">%s</a> <span class="badge %s">%s</span></li>'
            % (esc(e['l']), esc(cards.get(o, {}).get('u', o.split('/')[-1] + '.html')),
               esc(cards.get(o, {}).get('t', o)), esc(e['st']), esc(e['st']))
            for e, o in rels) + '</ul>'
    else:
        rel_html = '<p class="hint">暂无关系边（证据不足者不立边，见报告 4.4）。</p>'
    body = ('<div class="crumb"><a href="../../index.html">首页</a> / '
            '<a href="../../knowledge/index.html?type=%s">%s</a> / %s</div>'
            '<div class="card"><h1 style="margin:0 0 6px;font-size:24px;color:#1F4E79">%s</h1>'
            '<div class="tagrow"><span class="badge">%s</span><span class="badge">%s</span>'
            '<span class="badge">%s</span><span class="badge">%d 条证据</span></div>'
            '<p class="hint"><code>%s</code>　·　英文：%s</p></div>'
            '<div class="card unit-body"><h2>知识元正文</h2>%s</div>'
            '<div class="card"><h2>逐字证据表（%d 条）</h2>%s</div>'
            '<div class="card"><h2>关联关系（%d 条）</h2>%s'
            '<p style="margin-top:14px"><a href="../../knowledge-graph.html">在知识图谱中查看 →</a></p></div>'
            % (esc(c['ty']), esc(c['ty_zh']), esc(c['t']), esc(c['t']), esc(c['ty_zh']),
               esc(c['ty']), esc(c['st'] or '未标子类型'), c['ev'], esc(c['id']),
               esc(c['en'] or '—'), md2html(c['body'], '../../figures/'),
               c['ev'], evd_table(c['ev_lines']), len(rels), rel_html))
    write(DOCS / 'units' / c['dir'] / (c['slug'] + '.html'),
          shell(c['t'], body, '../../', ''))

# 清理旧版单元页：只保留本次卡片清单对应的 HTML，避免站点里残留已归档废稿
expected_units = {str(DOCS / 'units' / c['u'].replace('/', os.sep)) for c in cards.values()}
for dp, _, fn in os.walk(DOCS / 'units'):
    for name in fn:
        if not name.endswith('.html'):
            continue
        p = os.path.join(dp, name)
        if str(p).replace('\\', '/') not in {e.replace('\\', '/') for e in expected_units}:
            os.remove(p)

print('OK  cards=%d  evidence_lines=%d  edges=%d  connected=%d  components=%d  largest=%d'
      % (len(cards), evd_count_total, len(edges), len(adj), len(comps), meta['largest']))
# 图谱页：数据/脚本全内联，file:// 双击与线上均可交互
import subprocess, sys
subprocess.run([sys.executable, str(ROOT / '系统源码' / '05-scripts' / 'build_graph_net.py')], check=True)
print('    site files:', sum(1 for _ in DOCS.rglob('*.html')))
