# -*- coding: utf-8 -*-
"""知识图谱构建器。

【当前权威源】_graph_template.html —— 用户提供的「银白清晰交互版」星云图谱，
自包含单文件（内嵌最新全库节点与关系），深色银白主题、中文标签、
按类型分彩连线、悬停预览、拖动节点、松手弹簧回弹、拖画布、滚轮缩放、搜索、点击详情。
只要该模板存在，脚本直接把它复制到两个输出位置，下面的旧生成逻辑不再执行——
这样重建站点时不会把新版图谱覆盖回去。

（旧逻辑）力导向大网式知识图谱：降噪配色 + 分簇淡底 + 悬停预览 + 多次弹簧回弹。

产物：
  知识图谱.html              （仓库根目录）
  docs/knowledge-graph.html  （GitHub Pages 在线入口，内容相同）

设计要点（对齐用户给的参考图）：
  1) 打开即是一整张大网：默认显示全部有边节点与真实关系；节点按 15 类着色，
     连线取关联簇中心节点的类型色淡化显示；≥4 节点连通分量加极淡凸包底色，视觉上按簇聚拢；
     布局为纯力导向的不规则星图云，无矩形、椭圆或圆环边界。
  2) 降噪：边细而淡，只有度数≥3 的枢纽节点常驻中文标签，其余名称靠悬停浮层显示。
  3) 交互：悬停临时高亮邻居、点击锁定高亮并在右侧看详情；按住节点拖动（连线实时跟随），
     松手后按弹簧物理经 5—6 次余振回到原位，甩动带初速度；空白处拖动画布、滚轮缩放、
     可切「全部节点」、按类型筛选与名称搜索。
  4) 第 1 屏的分簇底色 / 节点 / 边 / 标签全部预渲染进 HTML，脚本被预览面板拦截时也可见完整大网。
  5) 零外部依赖；所有数据来自 docs/data/graph-data.js，不编造。

复现：cd 系统源码 && python 05-scripts/build_graph_net.py
"""
import json
import math
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# —— 权威模板优先：存在则直接复制到两个输出位置并退出，旧生成逻辑不执行 ——
TEMPLATE = Path(__file__).resolve().parent / '_graph_template.html'
if TEMPLATE.exists():
    # 二进制复制，避免 Windows 下换行符被改写（\n → \r\n）
    for target in (ROOT / '知识图谱.html', ROOT / 'docs' / 'knowledge-graph.html'):
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(TEMPLATE, target)
    g = json.loads((ROOT / '系统源码' / '03-knowledge' / 'graph.json').read_text(encoding='utf-8'))
    print('知识图谱：已从权威模板 _graph_template.html 生成（%d 节点 / %d 边）'
          % (len(g['nodes']), len(g['edges'])))
    sys.exit(0)
# ——————————————————————————————————————————————————————————

SRC = ROOT / 'docs' / 'data' / 'graph-data.js'
SITE = 'https://yudaoshan05-maker.github.io/world-design-history/'

raw = SRC.read_text(encoding='utf-8')
assert raw.startswith('window.GRAPH=')
G = json.loads(raw[len('window.GRAPH='):].rstrip().rstrip(';'))
E = G['edges']
NODES = {n['id']: n for n in G['nodes']}
TY = G['types']

# 度数
deg = {}
for e in E:
    deg[e['s']] = deg.get(e['s'], 0) + 1
    deg[e['t']] = deg.get(e['t'], 0) + 1
connected = [i for i in deg]

# ---- 力导向布局（Fruchterman-Reingold，纯 Python，缓存复用）----
# 原 graph-data.js 的 layout 把小分量排成了近似网格，视觉像棋盘；这里对有边节点
# 重新做力导向：相连节点吸引、全体互斥，自然散布铺满画布。孤立节点沿用原坐标。
import random, math
CACHE = ROOT / '系统源码' / '05-scripts' / '_graph_layout_organic.json'
W, H = 1000, 760
CX, CY = W / 2, H / 2
if CACHE.exists():
    FR = json.loads(CACHE.read_text(encoding='utf-8'))
else:
    ids = connected
    n = len(ids)
    idx = {v: i for i, v in enumerate(ids)}
    ed = [(idx[e['s']], idx[e['t']]) for e in E if e['s'] in idx and e['t'] in idx]
    random.seed(11)
    pos = [[random.uniform(60, W - 60), random.uniform(60, H - 60)] for _ in range(n)]
    k = 0.62 * math.sqrt(W * H / n)
    temp = k * 0.6
    for _it in range(260):
        disp = [[0.0, 0.0] for _ in range(n)]
        for i in range(n):
            xi, yi = pos[i]; di = disp[i]
            for j in range(i + 1, n):
                xj, yj = pos[j]; dx = xi - xj; dy = yi - yj; d2 = dx * dx + dy * dy
                if d2 < 1e-6:
                    dx = random.uniform(-1, 1); dy = random.uniform(-1, 1); d2 = dx * dx + dy * dy
                d = math.sqrt(d2); f = k * k / d; fx = f * dx / d; fy = f * dy / d
                di[0] += fx; di[1] += fy; disp[j][0] -= fx; disp[j][1] -= fy
        for u, v in ed:
            dx = pos[u][0] - pos[v][0]; dy = pos[u][1] - pos[v][1]
            d = math.sqrt(dx * dx + dy * dy) or 1e-6
            f = d * d / k; fx = f * dx / d; fy = f * dy / d
            disp[u][0] -= fx; disp[u][1] -= fy; disp[v][0] += fx; disp[v][1] += fy
        for i in range(n):
            dx, dy = disp[i]; d = math.sqrt(dx * dx + dy * dy)
            if d > 1e-6:
                m = min(d, temp) / d
                pos[i][0] += dx * m; pos[i][1] += dy * m
            # 只给极弱的中心引力防止飞散，不设任何矩形/椭圆边界
            pos[i][0] += (CX - pos[i][0]) * 0.006
            pos[i][1] += (CY - pos[i][1]) * 0.006
        temp *= 0.94
    # 最后整体缩放平移铺满画布；形状完全由力导向决定，不规则、无固定方向
    xs = [p[0] for p in pos]; ys = [p[1] for p in pos]
    sw, sh = (max(xs) - min(xs)) or 1, (max(ys) - min(ys)) or 1
    scale = min((W - 90) / sw, (H - 70) / sh)
    ox = CX - (min(xs) + max(xs)) / 2 * scale
    oy = CY - (min(ys) + max(ys)) / 2 * scale
    pos = [[x * scale + ox, y * scale + oy] for x, y in pos]
    FR = {ids[i]: [round(pos[i][0], 1), round(pos[i][1], 1)] for i in range(n)}
    CACHE.write_text(json.dumps(FR, ensure_ascii=False), encoding='utf-8')
    print('computed organic FR layout for', n, 'nodes')

def place(i):
    if i in FR:
        return FR[i][0], FR[i][1]
    # 孤立节点：若切到「全部节点」，放到画布外围淡淡铺开
    x0, y0 = G['layout'][i]
    return 15 + (x0 - G['meta'].get('_xmin', -3.4)) % 1 * (W - 30), 15 + (y0 % 1) * (H - 30)


def px(i):
    return place(i)[0]


def py(i):
    return place(i)[1]


def radius(i):
    return 3.2 + min(deg.get(i, 0), 10) * 0.9


def color(i):
    ty = NODES[i]['ty'] if i in NODES else ''
    return TY.get(ty, {}).get('color', '#37474f')


def label(i):
    t = NODES[i]['t'] if i in NODES else i
    return t if len(t) <= 11 else t[:10] + '…'


def pastel(hex_color, whiten=0.34):
    """把类型色向白色混合，得到参考图那种浅彩线；色相不变。"""
    h = hex_color.lstrip('#')
    rgb = [int(h[k:k + 2], 16) for k in (0, 2, 4)]
    return '#%02X%02X%02X' % tuple(round(c + (255 - c) * whiten) for c in rgb)


def edge_color(e):
    """连线颜色取两端中度数更高（更像是该簇中心）的节点类型色，形成按簇分色的效果。"""
    s, t = e['s'], e['t']
    a, b = NODES.get(s), NODES.get(t)
    if not a:
        return pastel(color(t))
    if not b:
        return pastel(color(s))
    hub = a if deg.get(s, 0) >= deg.get(t, 0) else b
    return pastel(color(hub['id']))


def esc(v):
    return (str(v).replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


# ---- 连通分量淡色轮廓：把同簇轻轻圈起来，既降噪又像参考图的色块分组 ----
adj = {}
for e in E:
    if e['s'] in deg and e['t'] in deg:
        adj.setdefault(e['s'], set()).add(e['t'])
        adj.setdefault(e['t'], set()).add(e['s'])
seen = set()
comps = []
for i in connected:
    if i in seen:
        continue
    stack, comp = [i], []
    seen.add(i)
    while stack:
        u = stack.pop()
        comp.append(u)
        for v in adj.get(u, ()):
            if v not in seen:
                seen.add(v)
                stack.append(v)
    comps.append(comp)


def convex_hull(points):
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


HULLS = []
for comp in comps:
    if len(comp) < 4:
        continue
    pts = [(px(i), py(i)) for i in comp]
    if len(set(pts)) < 3:
        continue
    hull = convex_hull(pts)
    cx = sum(p[0] for p in hull) / len(hull)
    cy = sum(p[1] for p in hull) / len(hull)
    spread = 1.17
    pts2 = [[round(cx + (x - cx) * spread, 1), round(cy + (y - cy) * spread, 1)] for x, y in hull]
    counts = {}
    for i in comp:
        ty = NODES.get(i, {}).get('ty', '')
        counts[ty] = counts.get(ty, 0) + 1
    dom = max(counts, key=counts.get) if counts else ''
    dom_color = TY.get(dom, {}).get('color', '#37474f')
    HULLS.append({'pts': pts2, 'c': pastel(dom_color, 0.80), 'n': len(comp)})

HULL_SVG = '\n'.join(
    '<polygon class="hull" points="%s" fill="%s"/>'
    % (' '.join('%.1f,%.1f' % tuple(p) for p in h['pts']), h['c']) for h in HULLS)


# ---- 预渲染：边 + 节点 + 中文标签（脚本禁用时仍是一张完整大网）----
edge_svg = []
for e in E:
    if e['s'] in deg and e['t'] in deg:
        edge_svg.append('<line class="lnk" stroke="%s" data-s="%s" data-t="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'
                        % (edge_color(e), esc(e['s']), esc(e['t']), px(e['s']), py(e['s']), px(e['t']), py(e['t'])))
node_svg = []
for i in connected:
    r = radius(i)
    x, y = px(i), py(i)
    show = deg.get(i, 0) >= 3  # 只给枢纽节点常驻标签，其余靠悬停/点击显示，避免一片糊
    node_svg.append(
        '<g class="nd" data-id="%s" transform="translate(%.1f,%.1f)">'
        '<circle r="%.1f" fill="%s"/>'
        '%s</g>' % (esc(i), x, y, r, color(i),
                    ('<text class="lab" x="%.1f" y="%.1f">%s</text>' % (r + 2.5, 3.2, esc(label(i)))) if show else ''))
STATIC_EDGES = '\n'.join(edge_svg)
STATIC_NODES = '\n'.join(node_svg)

# 供脚本交互的精简数据：全部节点的坐标/标题/度数/类型 + 边
payload = {
    'nodes': [{'id': i, 'x': px(i), 'y': py(i), 'hx': px(i), 'hy': py(i), 'r': round(radius(i), 1),
               't': NODES[i]['t'], 'ty': NODES[i]['ty'], 'd': deg.get(i, 0),
               'c': color(i), 'ev': NODES[i].get('ev', 0), 'ch': NODES[i].get('ch') or []}
              for i in G['layout'] if i in NODES],
    'edges': [{'s': e['s'], 't': e['t'], 'p': e.get('l') or e.get('p', ''), 'c': edge_color(e)}
              for e in E if e['s'] in deg and e['t'] in deg],
    'hulls': HULLS,
    'types': {k: v['zh'] for k, v in TY.items()},
    'meta': G['meta'], 'site': SITE,
}
data_js = json.dumps(payload, ensure_ascii=False, separators=(',', ':'))
data_js = data_js.replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')

TPL = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>知识图谱 · 世界设计史（力导向大网 · 可拖拽）</title>
<style>
*{box-sizing:border-box}
body{margin:0;font:14px/1.6 -apple-system,"Segoe UI","Microsoft YaHei",sans-serif;color:#1d2b3a;background:#eef3f8}
header{background:linear-gradient(110deg,#16456e,#2e86ab);color:#fff;padding:12px 22px}
header h1{margin:0;font-size:19px;font-weight:650}
header p{margin:3px 0 0;font-size:12.5px;opacity:.9}
.tip{background:#fff8e6;border-bottom:1px solid #f0dfae;padding:7px 22px;font-size:12.5px;color:#7a5a12}
.tip b{color:#a8640a}
.bar{background:#fff;border-bottom:1px solid #dbe4ee;padding:8px 22px;display:flex;gap:8px;align-items:center;flex-wrap:wrap}
button{font:inherit;font-size:12.5px;padding:5px 11px;border:1px solid #c2d2e2;border-radius:6px;background:#fff;color:#294159;cursor:pointer}
button:hover{background:#eaf3fb}button.on{background:#1f6fb2;border-color:#1f6fb2;color:#fff}
input{font:inherit;font-size:12.5px;padding:5px 10px;border:1px solid #c2d2e2;border-radius:6px;min-width:200px}
#legend{display:flex;gap:5px;flex-wrap:wrap}
.lg{font-size:11px;padding:2px 7px;border:1px solid #d5e0ec;border-radius:11px;cursor:pointer;user-select:none;background:#fff}
.lg i{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:4px;vertical-align:-1px}
.lg.off{opacity:.35;text-decoration:line-through}
.spacer{flex:1}
.wrap{display:flex;gap:10px;padding:10px;height:calc(100vh - 150px);min-height:520px}
.canvas{flex:1;min-width:0;background:radial-gradient(circle at 50% 45%,rgba(255,255,255,.95) 0%,rgba(238,243,248,.76) 52%,rgba(238,243,248,0) 72%);border:0;border-radius:14px;overflow:hidden;position:relative}
#g{width:100%;height:100%;display:block;background:transparent;cursor:grab;touch-action:none}
#g.drag{cursor:grabbing}
.hull{stroke:none;opacity:.30}
.lnk{stroke-width:.75;stroke-opacity:.42;stroke-linecap:round}
.lnk.hot{stroke:#e2603f;stroke-width:2.1;stroke-opacity:1}
.nd{cursor:pointer}
.nd circle{stroke:#fff;stroke-width:1.3;filter:drop-shadow(0 1px 1.8px rgba(28,62,92,.22));transition:stroke-width .12s}
.nd:hover circle{stroke:#16456e;stroke-width:2.2}
.nd.dim{opacity:.10}.nd.nb circle{stroke:#e2603f;stroke-width:2.3}
.nd.sel circle{stroke:#c0392b;stroke-width:2.8}
.lab{font-size:8px;fill:#41566b;pointer-events:none;user-select:none;paint-order:stroke;stroke:#fff;stroke-width:2.4px;letter-spacing:.2px}
.lab.dim{opacity:.08}
.tipfloat{display:none;position:fixed;z-index:20;pointer-events:none;background:rgba(255,255,255,.97);border:1px solid #d7e3ef;border-radius:7px;padding:5px 9px;font-size:12px;color:#2d4359;box-shadow:0 5px 18px rgba(25,60,95,.16)}
.tipfloat b{font-weight:650}
aside{width:320px;flex:none;background:#fff;border:1px solid #dbe4ee;border-radius:9px;padding:12px;overflow:auto}
aside h3{margin:0 0 7px;font-size:15px;color:#16456e}
.kv{font-size:12.5px;color:#5b6e84;margin:3px 0}
.badge{display:inline-block;font-size:11px;padding:2px 7px;border-radius:10px;color:#fff;margin:2px 4px 2px 0}
.nb{list-style:none;padding:0;margin:6px 0 0}
.nb li{font-size:12.5px;padding:7px 8px;border:1px solid #e2ebf3;border-radius:6px;margin-bottom:5px;cursor:pointer;background:#fbfdff}
.nb li:hover{border-color:#1f6fb2;background:#eef6fd}
.nb small{display:block;color:#8494a6;font-size:11px}
.hint{font-size:12px;color:#8494a6}
@media(max-width:900px){.wrap{flex-direction:column;height:auto}.canvas{height:66vh}aside{width:100%;max-height:40vh}}
</style>
</head>
<body>
<header>
  <h1>知识图谱与关联可视化 · 世界设计史（力导向大网）</h1>
  <p>__NODES__ 条知识元 · __EDGES__ 条知识关系 · __TYPES__ 类 · __CH__ 章　默认铺开 __CN__ 个有关系节点（全部节点可一键切换）</p>
</header>
<div class="tip"><b>操作：</b><b>悬停节点</b>即预览名称与邻居 · 按住<b>节点</b>拖动它，<b>松手会「咚咚」几下弹回原位</b> · 按住<b>空白处</b>拖动画布 · <b>滚轮</b>缩放 · <b>点击节点</b>锁定高亮并在右侧看详情 · 淡色底块为关联簇，连线按类型分成同色系浅彩线 · 点类型标签可筛选。预览面板点不动时，用浏览器打开或点在线版。</div>
<div class="bar">
  <button id="m-net" class="on">关系网络（__CN__）</button>
  <button id="m-all">全部节点（__NODES__）</button>
  <button id="reset">复位视图</button>
  <input id="q" placeholder="搜索知识元，回车定位">
  <span class="spacer"></span>
  <span id="legend"></span>
</div>
<div class="wrap">
  <div class="canvas"><svg id="g" viewBox="0 0 1000 760" preserveAspectRatio="xMidYMid meet">
    <g id="viewport">
      <g id="hulls">__STATIC_HULLS__</g>
      <g id="edges">__STATIC_EDGES__</g>
      <g id="nodes">__STATIC_NODES__</g>
    </g>
  </svg>
  <div class="tipfloat" id="tipfloat"></div></div>
  <aside id="detail">
    <h3>节点详情</h3>
    <p class="hint" id="hint">点击任意节点：中心高亮、关系邻居标红、右侧显示该知识元的标题／类型／章节／证据行数与全部关系谓词。邻居可继续点击。</p>
    <div id="hits"></div>
  </aside>
</div>
<script>window.DATA=__DATA__;</script>
<script>
(function(){
'use strict';
var D=window.DATA, ND={}, BY={}, TYPE=D.types, svg=document.getElementById('g'),
    vp=document.getElementById('viewport'), gh=document.getElementById('hulls'),
    ge=document.getElementById('edges'), gn=document.getElementById('nodes'),
    detail=document.getElementById('detail'), tip=document.getElementById('tipfloat'),
    q=document.getElementById('q'), legend=document.getElementById('legend');
D.nodes.forEach(function(n){ND[n.id]=n;});
D.edges.forEach(function(e){(BY[e.s]=BY[e.s]||[]).push(e);(BY[e.t]=BY[e.t]||[]).push(e);});
var view={x:0,y:0,w:1000,h:760}, mode='net', hidden={}, sel=null, hover=null;
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
function zh(ty){return TYPE[ty]||ty;}
function apply(){svg.setAttribute('viewBox',[view.x,view.y,view.w,view.h].join(' '));
  var fs=Math.max(4,view.w*0.0085).toFixed(2);gn.setAttribute('font-size',fs);}
function reset(){view={x:0,y:0,w:1000,h:760};apply();
  Object.keys(SPRING).forEach(stopSpring);
  D.nodes.forEach(function(n){n.x=n.hx;n.y=n.hy;});draw();}
function visible(n){return !hidden[n.ty] && (mode==='all'||n.d>0);}
function draw(){
  Object.keys(SPRING).forEach(stopSpring);
  var ns=D.nodes.filter(visible);
  var es=D.edges.filter(function(e){return ND[e.s]&&ND[e.t]&&visible(ND[e.s])&&visible(ND[e.t]);});
  gh.innerHTML=(D.hulls||[]).map(function(h){return '<polygon class="hull" fill="'+h.c+'" points="'+h.pts.map(function(p){return p[0]+','+p[1];}).join(' ')+'"/>';}).join('');
  ge.innerHTML=es.map(function(e){return '<line class="lnk" stroke="'+e.c+'" data-s="'+esc(e.s)+'" data-t="'+esc(e.t)+'" x1="'+ND[e.s].x+'" y1="'+ND[e.s].y+'" x2="'+ND[e.t].x+'" y2="'+ND[e.t].y+'"/>';}).join('');
  gn.innerHTML=ns.map(function(n){var show=n.d>=3;
    return '<g class="nd" data-id="'+esc(n.id)+'" transform="translate('+n.x+','+n.y+')">'+
      '<circle r="'+n.r+'" fill="'+n.c+'"/>'+(show?'<text class="lab" x="'+(n.r+2.5)+'" y="3.2">'+esc(n.t.length>11?n.t.slice(0,10)+'…':n.t)+'</text>':'')+'</g>';}).join('');
  bind();
}
var SPRING={};
function stopSpring(id){if(SPRING[id]){cancelAnimationFrame(SPRING[id]);delete SPRING[id];}}
function moveNodeLines(n){
  Array.prototype.forEach.call(ge.querySelectorAll('.lnk'),function(el){
    var s=ND[el.getAttribute('data-s')],t=ND[el.getAttribute('data-t')];
    if(s===n){el.setAttribute('x1',n.x);el.setAttribute('y1',n.y);}
    if(t===n){el.setAttribute('x2',n.x);el.setAttribute('y2',n.y);}
  });
}
// 松手后弹簧物理回弹：带 5—6 次可见余振，像「咚咚咚」弹回原位；甩动会给初速度
function springBack(dn){
  var n=dn.n,el=dn.el,hx=n.hx,hy=n.hy;
  if(hx===undefined||hy===undefined)return;
  var clamp=function(v){return Math.max(-16,Math.min(16,v||0));};
  var vx=clamp(dn.vx)*0.72, vy=clamp(dn.vy)*0.72, k=0.19, damp=0.83;
  function step(){
    vx=(vx+(hx-n.x)*k)*damp;vy=(vy+(hy-n.y)*k)*damp;
    n.x=+(n.x+vx).toFixed(1);n.y=+(n.y+vy).toFixed(1);
    el.setAttribute('transform','translate('+n.x+','+n.y+')');moveNodeLines(n);
    if(Math.abs(hx-n.x)<0.35&&Math.abs(hy-n.y)<0.35&&Math.abs(vx)<0.35&&Math.abs(vy)<0.35){
      n.x=hx;n.y=hy;el.setAttribute('transform','translate('+hx+','+hy+')');moveNodeLines(n);delete SPRING[n.id];
    }else{SPRING[n.id]=requestAnimationFrame(step);}
  }
  SPRING[n.id]=requestAnimationFrame(step);
}
function bind(){
  Array.prototype.forEach.call(gn.querySelectorAll('.nd'),function(el){
    var id=el.getAttribute('data-id'),n=ND[id];
    el.onmousedown=function(e){e.stopPropagation();stopSpring(id);var p=toSvg(e);
      dragNode={el:el,n:n,dx:p.x-n.x,dy:p.y-n.y,sx:n.x,sy:n.y,vx:0,vy:0};
      svg.classList.add('drag');tip.style.display='none';};
    el.onmouseenter=function(e){if(dragNode)return;hover=id;focusNode(id);showTip(e,n);};
    el.onmousemove=function(e){if(tip.style.display==='block')placeTip(e);};
    el.onmouseleave=function(){if(hover===id){hover=null;focusNode(sel);}tip.style.display='none';};
    el.onclick=function(e){e.stopPropagation();if(moved>4)return;clickNode(id);};
  });
}
function toSvg(e){var t=svg.getBoundingClientRect();return{x:view.x+(e.clientX-t.left)/t.width*view.w,y:view.y+(e.clientY-t.top)/t.height*view.h};}
function placeTip(e){tip.style.left=Math.min(window.innerWidth-200,e.clientX+14)+'px';tip.style.top=Math.min(window.innerHeight-80,e.clientY+14)+'px';}
function showTip(e,n){tip.innerHTML='<b>'+esc(n.t)+'</b><br><span style="color:'+n.c+'">●</span> '+esc(zh(n.ty))+' · '+n.d+' 条关系';tip.style.display='block';placeTip(e);}
function clearFocus(){
  Array.prototype.forEach.call(gn.querySelectorAll('.nd'),function(el){el.classList.remove('sel','nb','dim');});
  Array.prototype.forEach.call(ge.querySelectorAll('.lnk'),function(el){el.classList.remove('hot','dim');});
}
function focusNode(id){
  clearFocus();if(!id)return;
  var links=(BY[id]||[]),others={};
  links.forEach(function(e){var o=e.s===id?e.t:e.s;others[o]=1;});
  var sEl=gn.querySelector('.nd[data-id="'+css(id)+'"]');if(sEl)sEl.classList.add('sel');
  Object.keys(others).forEach(function(o){var el=gn.querySelector('.nd[data-id="'+css(o)+'"]');if(el)el.classList.add('nb');});
  links.forEach(function(e){var el=ge.querySelector('.lnk[data-s="'+css(e.s)+'"][data-t="'+css(e.t)+'"]');if(el)el.classList.add('hot');});
}
function clickNode(id){
  sel=id;var n=ND[id];if(!n)return;
  var links=(BY[id]||[]);
  focusNode(id);
  var chs=(n.ch||[]).map(function(c){return c.replace('ch','第')+'章';}).join('、')||'—';
  detail.innerHTML='<h3>'+esc(n.t)+'</h3>'+
   '<div class="kv">类型：<span class="badge" style="background:'+n.c+'">'+esc(zh(n.ty))+'</span></div>'+
   '<div class="kv">章节：'+esc(chs)+'　证据行：'+n.ev+' 条</div>'+
   '<div class="kv">关系：'+links.length+' 条</div>'+
   '<h3 style="margin-top:12px;font-size:13px">关系邻居（可点）</h3><ul class="nb">'+
   links.map(function(e){var o=e.s===id?e.t:e.s;return '<li data-id="'+esc(o)+'"><b>'+esc((ND[o]||{}).t||o)+'</b><small>'+esc(e.p)+'</small></li>';}).join('')+'</ul>';
  Array.prototype.forEach.call(detail.querySelectorAll('.nb li'),function(el){el.onclick=function(){clickNode(el.getAttribute('data-id'));};});
}
function css(s){return s.replace(/[^\w\-:]/g,function(c){return '\\'+c;});}
// 图例
Object.keys(TYPE).forEach(function(ty){var b=document.createElement('span');b.className='lg';
  var col=(D.nodes.find(function(n){return n.ty===ty;})||{}).c||'#888';
  b.innerHTML='<i style="background:'+col+'"></i>'+esc(TYPE[ty]);
  b.onclick=function(){hidden[ty]=!hidden[ty];b.classList.toggle('off');draw();};legend.appendChild(b);});
// 视图切换
var bn=document.getElementById('m-net'),ba=document.getElementById('m-all');
bn.onclick=function(){mode='net';bn.classList.add('on');ba.classList.remove('on');draw();};
ba.onclick=function(){mode='all';ba.classList.add('on');bn.classList.remove('on');draw();};
document.getElementById('reset').onclick=function(){reset();};
q.addEventListener('keydown',function(e){if(e.keyCode!==13)return;var v=q.value.trim().toLowerCase();if(!v)return;
  var f=null;D.nodes.forEach(function(n){if(!f&&n.t.toLowerCase().indexOf(v)>=0)f=n;});
  if(f){mode='all';ba.classList.add('on');bn.classList.remove('on');draw();view.w=160;view.h=160*760/1000;view.x=f.x-80;view.y=f.y-60;apply();clickNode(f.id);}else alert('未找到：'+q.value);});
// 画布拖拽 / 节点拖拽 / 缩放
var drag=null,dragNode=null,moved=0;
svg.addEventListener('mousedown',function(e){if(e.button!==0||dragNode)return;drag={x:e.clientX,y:e.clientY,v:{x:view.x,y:view.y}};moved=0;svg.classList.add('drag');});
svg.addEventListener('click',function(){if(moved>4)return;sel=null;focusNode(null);});
function dragMove(e){
  var p=toSvg(e),n=dragNode.n,ox=n.x,oy=n.y;
  n.x=Math.round((p.x-dragNode.dx)*10)/10;n.y=Math.round((p.y-dragNode.dy)*10)/10;
  dragNode.vx=n.x-ox;dragNode.vy=n.y-oy;
  if(Math.abs(n.x-dragNode.sx)+Math.abs(n.y-dragNode.sy)>1.5)moved=1;
  dragNode.el.setAttribute('transform','translate('+n.x+','+n.y+')');moveNodeLines(n);
}
window.addEventListener('mousemove',function(e){
  if(dragNode){dragMove(e);return;}
  if(!drag)return;var t=svg.getBoundingClientRect();
  var dx=(e.clientX-drag.x)/t.width*view.w,dy=(e.clientY-drag.y)/t.height*view.h;
  if(Math.abs(e.clientX-drag.x)+Math.abs(e.clientY-drag.y)>4)moved=1;
  view.x=drag.v.x-dx;view.y=drag.v.y-dy;apply();});
window.addEventListener('mouseup',function(){svg.classList.remove('drag');
  if(dragNode){springBack(dragNode);dragNode=null;}
  drag=null;setTimeout(function(){moved=0;},60);});
svg.addEventListener('wheel',function(e){e.preventDefault();var f=e.deltaY<0?0.88:1.14,nw=Math.min(3000,Math.max(6,view.w*f)),nh=nw*view.h/view.w;
  var kx=(view.w-nw)/view.w,ky=(view.h-nh)/view.h,t=svg.getBoundingClientRect(),px=(e.clientX-t.left)/t.width,py=(e.clientY-t.top)/t.height;
  view.x+=kx*view.w*px;view.y+=ky*view.h*py;view.w=nw;view.h=nh;apply();},{passive:false});
// 触摸：单指拖节点 / 拖画布
svg.addEventListener('touchstart',function(e){
  if(e.touches.length!==1)return;
  var t=e.touches[0],hit=document.elementFromPoint(t.clientX,t.clientY),el=hit&&hit.closest?hit.closest('.nd'):null;
  if(el&&gn.contains(el)){var id=el.getAttribute('data-id'),n=ND[id];stopSpring(id);var p=toSvg(t);
    dragNode={el:el,n:n,dx:p.x-n.x,dy:p.y-n.y,sx:n.x,sy:n.y,vx:0,vy:0};moved=0;svg.classList.add('drag');tip.style.display='none';}
  else{drag={x:t.clientX,y:t.clientY,v:{x:view.x,y:view.y}};moved=0;}
},{passive:true});
svg.addEventListener('touchmove',function(e){
  if(dragNode){dragMove(e.touches[0]);return;}
  if(!drag)return;var t=svg.getBoundingClientRect(),p=e.touches[0];
  if(Math.abs(p.clientX-drag.x)+Math.abs(p.clientY-drag.y)>4)moved=1;
  view.x=drag.v.x-(p.clientX-drag.x)/t.width*view.w;view.y=drag.v.y-(p.clientY-drag.y)/t.height*view.h;apply();
},{passive:true});
svg.addEventListener('touchend',function(){svg.classList.remove('drag');
  if(dragNode){springBack(dragNode);dragNode=null;}
  drag=null;setTimeout(function(){moved=0;},60);});
// 初始化：重绘一次以绑定全部事件（预渲染内容保证脚本被禁时仍可见完整大网）
draw();
})();
</script>
</body>
</html>
'''

html = (TPL.replace('__DATA__', data_js)
        .replace('__STATIC_HULLS__', HULL_SVG)
        .replace('__STATIC_EDGES__', STATIC_EDGES)
        .replace('__STATIC_NODES__', STATIC_NODES)
        .replace('__NODES__', str(G['meta']['nodes']))
        .replace('__EDGES__', str(G['meta']['edges']))
        .replace('__TYPES__', str(len(TY)))
        .replace('__CH__', '23')
        .replace('__CN__', str(len(connected))))

for out in (ROOT / '知识图谱.html', ROOT / 'docs' / 'knowledge-graph.html'):
    out.write_text(html, encoding='utf-8')
    print('written', out.relative_to(ROOT), len(html.encode('utf-8')), 'bytes')
print('OK connected=%d edges=%d all=%d' % (len(connected), len(E), len(G['nodes'])))
