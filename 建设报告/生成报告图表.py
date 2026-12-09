# -*- coding: utf-8 -*-
"""为《设计史论知识库建设报告》生成 3 张 300dpi 高清图表。数据源：my-agent 全库只读统计。"""
import json, re, math, random, collections
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"C:\Users\xue\Desktop\知识库\my-agent")
OUT = Path(r"C:\Users\xue\WorkBuddy\2026-12-07-20-11-36\wenxian\建设报告\figures")
OUT.mkdir(parents=True, exist_ok=True)

REG = "C:/Windows/Fonts/msyh.ttc"
BLD = "C:/Windows/Fonts/msyhbd.ttc"
def F(sz, bold=False):
    return ImageFont.truetype(BLD if bold else REG, sz)

NAVY, BLUE, ORANGE, TEAL, GREEN = "#1F4E79", "#2E86AB", "#E08A1E", "#17A2A2", "#4E9A51"
PURPLE, GREY, GRID, INK, BG = "#8B5FBF", "#8A94A6", "#E3E8EF", "#22303F", "#FFFFFF"

TYPE_ZH = {
    "persons": "人物 person", "concepts": "概念 concept", "works": "作品/器物 work",
    "institutions": "机构 institution", "publications": "文献 publication", "terms": "术语 term",
    "events": "事件 event", "buildings": "建筑 building", "procedures": "工序 procedure",
    "polities": "政治主体 polity", "cultures": "文化 culture", "places": "地点 place",
    "civilizations": "文明 civilization", "families": "家族 family", "archives": "档案 archive",
}
TYPE_COLOR = {
    "persons": NAVY, "institutions": GREEN, "works": ORANGE, "publications": TEAL,
    "concepts": PURPLE, "terms": BLUE, "buildings": "#B0563C", "events": "#C0392B",
    "procedures": "#7A8B99", "places": "#5D6D7E", "polities": "#9B7E46",
    "cultures": "#A0568B", "civilizations": "#6C7A89", "families": "#3E7C7C", "archives": "#836953",
}

def new(w, h):
    im = Image.new("RGB", (w, h), BG)
    return im, ImageDraw.Draw(im)

def header(d, w, title, sub, note=""):
    d.text((60, 46), title, font=F(46, True), fill=NAVY)
    d.text((62, 112), sub, font=F(25), fill=GREY)
    d.line([(60, 160), (w - 60, 160)], fill=GRID, width=3)
    if note:
        d.text((62, 178), note, font=F(22), fill=GREY)

def footer(d, w, h, txt):
    d.line([(60, h - 92), (w - 60, h - 92)], fill=GRID, width=2)
    d.text((62, h - 76), txt, font=F(21), fill=GREY)

def save(im, name):
    p = OUT / name
    im.save(p, dpi=(300, 300))
    print("saved", p.name, im.size)

# ---------- 数据 ----------
units = [p for p in (ROOT / "03-knowledge/units").rglob("*.md") if not p.name.startswith("_")]
bytype = collections.Counter(p.parent.name for p in units)
bych, evch, nocard = collections.Counter(), collections.Counter(), 0
for p in units:
    t = p.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"第\s*(\d+)\s*章", t)
    if m: bych[int(m.group(1))] += 1
    else: nocard += 1
for p in (ROOT / "03-knowledge/evidence").rglob("*.md"):
    for l in p.read_text(encoding="utf-8", errors="ignore").split("\n"):
        if l.startswith("| evd-"):
            m = re.search(r"ch(\d\d)\s+L", l)
            if m: evch[int(m.group(1))] += 1
chs = sorted(set(bych) | set(evch))
g = json.loads((ROOT / "03-knowledge/graph.json").read_text(encoding="utf-8"))
nodes_all = {n["id"]: n for n in g["nodes"]}
edges_all = g["edges"]

# ================= 图 1：15 类知识元分布 =================
W, H = 2400, 1760
im, d = new(W, H)
header(d, W, "图 1  知识元分类体系与实际分布（15 类）",
       "统计口径：03-knowledge/units/ 下全部有效卡片文件，共 %d 张；按 type 目录归类" % len(units),
       "横轴为卡片数；括号内为占全库比例。数据源：2026-12-09 全库快照。")
items = bytype.most_common()
x0, y0, bar_h, gap = 560, 240, 68, 20
maxv = max(v for _, v in items)
scale = 1320 / maxv
for i, (t, v) in enumerate(items):
    y = y0 + i * (bar_h + gap)
    d.rounded_rectangle([(x0, y), (x0 + int(v * scale), y + bar_h)], radius=8,
                        fill=TYPE_COLOR.get(t, GREY))
    d.text((x0 - 22, y + bar_h / 2), TYPE_ZH.get(t, t), font=F(25), fill=INK, anchor="rm")
    d.text((x0 + int(v * scale) + 18, y + bar_h / 2),
           "%d  (%.1f%%)" % (v, v * 100 / len(units)), font=F(25, True), fill=NAVY, anchor="lm")
# 网格
for tick in range(0, maxv + 1, 200):
    x = x0 + int(tick * scale)
    d.line([(x, y0 - 22), (x, y0 + len(items) * (bar_h + gap) - gap)], fill=GRID, width=2)
    d.text((x, y0 - 38), str(tick), font=F(21), fill=GREY, anchor="mm")
footer(d, W, H, "说明：知识种类优先于对象种类（01-rules/01-boundary.md 判定树）；「人物」占比最高，源于设计史对设计者、赞助人与批评者的强依赖。")
save(im, "图1_知识元类型分布.png")

# ================= 图 2：ch01—ch37 密度 =================
W, H = 2600, 1420
im, d = new(W, H)
header(d, W, "图 2  章节知识元与逐字证据行密度（ch01—ch37）",
       "蓝柱＝该章知识元卡片数；橙线＝该章逐字引文证据行数。ch01—ch37 均已落盘。",
       "证据行口径：03-knowledge/evidence/ 下以 | evd- 开头、含 chNN L 行号的 9 列表行。")
L, R, T, B = 150, W - 90, 290, H - 210
maxv = max(max(bych[c] for c in chs), max(evch[c] for c in chs))
def Y(v): return B - (B - T) * v / (maxv * 1.12)
def X(i): return L + (R - L) * (i + .5) / len(chs)
for tick in range(0, maxv + 1, 200):
    y = Y(tick)
    d.line([(L, y), (R, y)], fill=GRID, width=2)
    d.text((L - 18, y), str(tick), font=F(21), fill=GREY, anchor="rm")
bw = (R - L) / len(chs) * .56
for i, c in enumerate(chs):
    x = X(i)
    v = bych[c]
    d.rectangle([(x - bw / 2, Y(v)), (x + bw / 2, B)], fill=BLUE)
    d.rectangle([(x - bw / 2, Y(v)), (x + bw / 2, Y(v) + 8)], fill=NAVY)
    d.text((x, B + 26), "ch%02d" % c, font=F(20), fill=INK, anchor="mm")
    if v >= 200:
        d.text((x, Y(v) - 20), str(v), font=F(19, True), fill=NAVY, anchor="mm")
pts = [(X(i), Y(evch[c])) for i, c in enumerate(chs)]
d.line(pts, fill=ORANGE, width=6, joint="curve")
for x, y in pts:
    d.ellipse([(x - 8, y - 8), (x + 8, y + 8)], fill=ORANGE, outline=BG, width=3)
d.line([(L, B), (R, B)], fill=INK, width=3)
d.rectangle([(R - 620, 196), (R - 566, 220)], fill=BLUE)
d.text((R - 552, 208), "知识元（卡）", font=F(22), fill=INK, anchor="lm")
d.line([(R - 620, 240), (R - 566, 240)], fill=ORANGE, width=6)
d.text((R - 552, 240), "证据行", font=F(22), fill=INK, anchor="lm")
footer(d, W, H, "峰值：ch28（767 卡 / 1887 证据行）、ch31（395 / 1497）、ch32（379 / 1129）、ch37（388 卡）；证据/卡片比随章节方法成熟度上升。")
save(im, "图2_章节密度.png")

# ================= 图 3：核心关联子图 =================
adj = collections.defaultdict(set)
sub_edges = []
for e in edges_all:
    adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    sub_edges.append(e)
seen, comps = set(), []
for n in adj:
    if n in seen: continue
    stack, comp = [n], set()
    while stack:
        x = stack.pop()
        if x in comp: continue
        comp.add(x); stack += list(adj[x] - comp)
    seen |= comp; comps.append(comp)
comps.sort(key=len, reverse=True)
comp = comps[0]
cnodes = sorted(comp)
cedges = [e for e in sub_edges if e["source"] in comp and e["target"] in comp]
deg = collections.Counter()
for e in cedges:
    deg[e["source"]] += 1; deg[e["target"]] += 1
cnodes.sort(key=lambda n: -deg[n])

W, H = 2800, 1780
im, d = new(W, H)
header(d, W, "图 3  核心关联子图：拉斯金—莫里斯工艺美术运动关系网络",
       "取自 graph.json 最大连通分量：%d 个节点 / %d 条边；节点编号与右侧清单对应，圆点大小按度数，颜色按知识元类型。" % (len(cnodes), len(cedges)),
       "谓词受控（44 正向 + 反向），双向书写经 graph.py 按 inverse 归一去重；禁止 related_to / associated_with 泛关联。")

# 力导向布局
random.seed(7)
pos = {n: [random.uniform(-1, 1), random.uniform(-1, 1)] for n in cnodes}
# 高度数节点置于中心附近
for i, n in enumerate(cnodes[:6]):
    a = 2 * math.pi * i / 6
    pos[n] = [math.cos(a) * .45, math.sin(a) * .45]
k = 1.5
for it in range(420):
    temp = 0.28 * (1 - it / 420) + .012
    force = {n: [0.0, 0.0] for n in cnodes}
    for i, a in enumerate(cnodes):
        for b in cnodes[i + 1:]:
            dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
            dist = max(math.hypot(dx, dy), .06)
            rep = k * k / dist
            ux, uy = dx / dist, dy / dist
            force[a][0] += ux * rep; force[a][1] += uy * rep
            force[b][0] -= ux * rep; force[b][1] -= uy * rep
    for e in cedges:
        a, b = e["source"], e["target"]
        dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
        dist = max(math.hypot(dx, dy), .06)
        att = dist * dist / k
        ux, uy = dx / dist, dy / dist
        force[a][0] -= ux * att; force[a][1] -= uy * att
        force[b][0] += ux * att; force[b][1] += uy * att
    for n in cnodes:
        fv = force[n]
        fl = max(math.hypot(fv[0], fv[1]), .001)
        step = min(fl, 1.0) * temp
        pos[n][0] += fv[0] / fl * step
        pos[n][1] += fv[1] / fl * step
xs = [p[0] for p in pos.values()]; ys = [p[1] for p in pos.values()]
xmin, xmax, ymin, ymax = min(xs), max(xs), min(ys), max(ys)
PX0, PX1, PY0, PY1 = 110, 1590, 280, H - 190
def P(n):
    x, y = pos[n]
    return (PX0 + (PX1 - PX0) * (x - xmin) / max(xmax - xmin, .01),
            PY0 + (PY1 - PY0) * (y - ymin) / max(ymax - ymin, .01))
for e in cedges:
    a, b = P(e["source"]), P(e["target"])
    d.line([a, b], fill="#C9D4E0", width=3)
for i, n in enumerate(cnodes):
    x, y = P(n)
    r = 15 + min(deg[n], 10) * 2.1
    meta = nodes_all.get(n, {})
    col = TYPE_COLOR.get(meta.get("type", ""), GREY)
    d.ellipse([(x - r, y - r), (x + r, y + r)], fill=col, outline=BG, width=3)
    d.text((x, y), str(i + 1), font=F(21, True), fill=BG, anchor="mm")

# 右侧清单
LX, LY = 1690, 268
d.text((LX, LY - 46), "节点清单（按度数降序）", font=F(28, True), fill=NAVY)
colw, rowh = 520, 47
per = (H - LY - 130) // rowh
for i, n in enumerate(cnodes):
    cx = LX + (i // per) * colw
    cy = LY + (i % per) * rowh
    meta = nodes_all.get(n, {})
    col = TYPE_COLOR.get(meta.get("type", ""), GREY)
    d.ellipse([(cx, cy + 4), (cx + 16, cy + 20)], fill=col)
    title = meta.get("title", n.split("/")[-1])[:15]
    d.text((cx + 26, cy + 12), "%02d  %s" % (i + 1, title), font=F(21), fill=INK, anchor="lm")
d.text((LX, H - 178), "该子图可读出：拉斯金→莫里斯的师承／影响链、", font=F(22), fill=NAVY)
d.text((LX, H - 142), "红屋与世纪行会的组织关系、凯尔姆斯哥特印刷厂的著录链。", font=F(22), fill=NAVY)
footer(d, W, H, "局部截图用途：报告正文仅插入本图；全量交互图谱见仓库 知识图谱.html（7739 节点 / 313 边）。")
save(im, "图3_核心关联子图.png")

# ---------- 输出统计摘要 ----------
stat = {
    "cards_files": len(units), "unique_slugs": len({p.stem for p in units}),
    "bytype": dict(bytype), "bych": dict(sorted(bych.items())),
    "evidence_rows": sum(evch.values()), "evidence_bych": dict(sorted(evch.items())),
    "no_chapter_cards": nocard, "graph_nodes": len(g["nodes"]),
    "graph_edges": len(edges_all), "sub_nodes": len(cnodes), "sub_edges": len(cedges),
    "connected_components": len(comps), "top5_components": [len(c) for c in comps[:5]],
}
(OUT / "stats.json").write_text(json.dumps(stat, ensure_ascii=False, indent=2), encoding="utf-8")
print("stats:", json.dumps({k: v for k, v in stat.items() if not isinstance(v, dict)}, ensure_ascii=False))
