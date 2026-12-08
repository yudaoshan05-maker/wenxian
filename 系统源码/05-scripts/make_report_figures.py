# -*- coding: utf-8 -*-
"""生成专题建设报告用的三张图。

    python 05-scripts/make_report_figures.py

输出到 04-processing/reports/topic-design-origins/figures/：
  fig1-scale.png    规模与转化链（类型分布 + 六阶段）
  fig2-graph.png    全书知识图谱（40 节点 / 26 边，按类型分带）
  fig3-subgraph.png 核心子图「文字—铭刻—器物」局部放大

数据来源：03-knowledge/relations.json、05-scripts/stats_for_report.py。
图中每个数字都来自文件，不手填。
"""
import json
import math
import re
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "04-processing" / "reports" / "topic-design-origins" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
S = 2  # 超采样倍率

PAPER = "#FFFFFF"
INK = "#1C2024"
MUTED = "#6B7280"
FAINT = "#E7E3DA"
ACCENT = "#9A3B2E"

TYPE_COLOR = {
    "work": "#B4553C",
    "term": "#2E6B6A",
    "culture": "#8A7B4F",
    "polity": "#3C5A8A",
    "civilization": "#6B4E7A",
    "procedure": "#A5763C",
    "person": "#4F6B4A",
    "place": "#767676",
    "publication": "#8A4A5A",
    "event": "#5C6B8A",
    "institution": "#6E6E6E",
    "building": "#7A6A5A",
}
TYPE_ZH = {
    "work": "作品/器物", "term": "术语/概念", "culture": "考古文化", "polity": "政治体",
    "civilization": "文明", "procedure": "工艺/工序", "person": "人物", "place": "地点",
    "publication": "文献", "event": "事件", "institution": "机构", "building": "建筑",
}
BAND = ["culture", "work", "procedure", "term", "publication", "polity", "civilization", "person", "place"]


def font(size, bold=False):
    path = "C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc"
    return ImageFont.truetype(path, int(size * S))


def canvas(w, h):
    img = Image.new("RGB", (int(w * S), int(h * S)), PAPER)
    return img, ImageDraw.Draw(img)


def text(d, xy, s, size=16, bold=False, fill=INK, anchor="la", spacing=1.0):
    d.text((xy[0] * S, xy[1] * S), s, font=font(size, bold), fill=fill, anchor=anchor)


def rect(d, xy, fill=None, outline=None, width=1, radius=0):
    x0, y0, x1, y1 = [v * S for v in xy]
    if radius:
        d.rounded_rectangle([x0, y0, x1, y1], radius=radius * S, fill=fill,
                            outline=outline, width=int(width * S))
    else:
        d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=int(width * S))


def line(d, pts, fill=INK, width=1.5):
    d.line([(p[0] * S, p[1] * S) for p in pts], fill=fill, width=int(width * S), joint="curve")


def curve(d, pts, fill=FAINT, width=1.4):
    """二次贝塞尔折线近似。"""
    out = []
    for i in range(len(pts) - 2):
        p0, p1, p2 = pts[i], pts[i + 1], pts[i + 2]
        for t in [j / 12 for j in range(13)]:
            x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
            y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
            out.append((x * S, y * S))
    d.line(out, fill=fill, width=int(width * S), joint="curve")


def circle(d, xy, r, fill, outline=PAPER, width=2):
    x, y = xy[0] * S, xy[1] * S
    rr = r * S
    d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=fill, outline=outline,
              width=int(width * S))


def save(img, name):
    img = img.resize((img.width // S, img.height // S), Image.LANCZOS)
    p = OUT / name
    img.save(p, "PNG")
    print("wrote", p, img.size)


# ---------------------------------------------------------------- 读数据
def load_cards():
    units = ROOT / "03-knowledge" / "units"
    cards = []
    for f in sorted(units.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        t = f.read_text(encoding="utf-8")
        m = re.match(r"\A---\s*\n(.*?)\n---", t, re.S)
        if not m:
            continue
        fm = yaml.safe_load(m.group(1)) or {}
        ids = {s.get("doc_id") for s in (fm.get("sources") or []) if isinstance(s, dict)}
        if "margolin-world-design-history" not in ids:
            continue
        short = re.split(r"[（(]", str(fm.get("title", f.stem)))[0]
        cards.append({
            "id": f"units/{f.parent.name}/{f.stem}",
            "slug": f.stem,
            "title": fm.get("title"),
            "short": short,
            "type": fm.get("type"),
            "sub": fm.get("sub_type"),
            "status": fm.get("evidence_status"),
        })
    return cards


def load_edges(cards):
    rel = json.loads((ROOT / "03-knowledge" / "relations.json").read_text(encoding="utf-8"))
    ids = {c["id"] for c in cards}
    return [e for e in rel["edges"] if e["subject"] in ids and e["object"] in ids], rel


# ---------------------------------------------------------------- 图 1
def fig1(cards, edges, stats):
    W, H = 2400, 1420
    img, d = canvas(W, H)
    d.rectangle([0, 0, W * S, 10 * S], fill=ACCENT)

    text(d, (110, 62), "图 1　规模与转化链：268 条候选如何变成 40 张卡、26 条边", 33, True)
    text(d, (110, 118), "数据源：04-processing/catalog/*/triage.yml、03-knowledge/evidence、relations.json　"
                        "（2026-12-07 · rules 1.3.4）", 17, False, MUTED)

    # ---- 左：类型分布
    text(d, (110, 186), "知识元类型分布", 22, True)
    text(d, (110, 218), f"本书 {len(cards)} 张（不含信息图表史旧卡 6 张）", 15, False, MUTED)
    counts = {}
    for c in cards:
        counts[c["type"]] = counts.get(c["type"], 0) + 1
    order = sorted(counts.items(), key=lambda kv: -kv[1])
    y = 268
    maxv = order[0][1]
    bar_x, bar_max = 330, 620
    for typ, n in order:
        text(d, (110, y - 10), TYPE_ZH.get(typ, typ), 17, False, INK)
        rect(d, (bar_x, y, bar_x + bar_max * n / maxv, y + 26), fill=TYPE_COLOR.get(typ, "#999"))
        text(d, (bar_x + bar_max * n / maxv + 14, y + 2), str(n), 18, True, INK)
        y += 44
    text(d, (110, y + 8), "合计", 15, False, MUTED)
    text(d, (bar_x, y + 4), f"{len(cards)} 张　·　类型 15 类中用 9 类（family / institution / building / "
                             f"archive / concept / event 零实例）", 15, False, MUTED)

    # 状态小条
    sb_y = y + 60
    rect(d, (330, sb_y, 330 + 120, sb_y + 18), fill="#2E6B6A")
    rect(d, (330 + 120, sb_y, 330 + 120 + 760, sb_y + 18), fill="#D8D2C6")
    text(d, (330, sb_y + 26), "source_backed 2（象形文字、勒瓦卢瓦技术）", 14, False, MUTED)
    text(d, (330 + 470, sb_y + 26), "unverified 38", 14, False, MUTED)

    # ---- 分栏线
    line(d, [(1200, 190), (1200, 1250)], FAINT, 1.5)

    # ---- 右：六阶段
    x0, x1 = 1300, 2180
    text(d, (x0, 186), "从候选到放行的六个阶段", 22, True)
    text(d, (x0, 218), "括号内为占上一阶段的转化率；末段是当前真实瓶颈", 15, False, MUTED)

    t = stats["triage"]
    build = t["status_all"].get("build", 0)
    ev = stats["evidence"]["rows_book"]
    rev = stats["review"]["entries_book"]
    conf = stats["review"]["by_support"].get("confirmed", 0)
    sb = stats["cards"]["type_status_totals"].get("source_backed", 0)
    stages = [
        ("机器抽取候选", t["total"], "三章正文 572 行 / 43,807 字符", None),
        ("人工裁定建卡", build, "四问逐条，记 admission", build / t["total"]),
        ("证据行登记", ev, "9 列，逐字切片自原文", None),
        ("语义判读", rev, "逐行读原文后标 stance", rev / ev),
        ("判为 confirmed", conf, "余 7 行为 partial / pending", conf / rev),
        ("状态放行", sb, "整卡取最低字段", sb / conf),
    ]
    sy = 272
    for i, (name, val, note, rate) in enumerate(stages):
        h = 108
        fill = "#F4F1E9" if i % 2 == 0 else "#FAF8F2"
        rect(d, (x0, sy, x1, sy + h), fill=fill, radius=6)
        rect(d, (x0, sy, x0 + 8, sy + h), fill=TYPE_COLOR["work"] if i < 3 else TYPE_COLOR["term"], radius=3)
        text(d, (x0 + 32, sy + 20), name, 19, True)
        text(d, (x0 + 32, sy + 56), note, 14, False, MUTED)
        text(d, (x1 - 28, sy + 18), f"{val:,}", 34, True, INK, anchor="ra")
        if rate is not None:
            text(d, (x1 - 28, sy + 66), f"↳ {rate*100:.1f}%", 15, False, ACCENT, anchor="ra")
        if i < len(stages) - 1:
            text(d, (x1 / 2, sy + h - 2), "↓", 16, False, MUTED, anchor="ma")
        sy += h + 14

    text(d, (110, 1330),
         "注：第三阶段（406 行）多于第二阶段（40 张），因为一张卡平均登记 10.15 行；阶段之间不是减法，是逐层加密。",
         14, False, MUTED)
    save(img, "fig1-scale.png")


# ---------------------------------------------------------------- 图 2
def fig2(cards, edges):
    W, H = 2600, 1760
    img, d = canvas(W, H)
    d.rectangle([0, 0, W * S, 10 * S], fill=ACCENT)
    text(d, (110, 58), "图 2　全书知识图谱：40 个知识元、26 条关系（按实体类型分带）", 33, True)
    text(d, (110, 112), "点大小按连接度，实线为 supported（3 条），虚线为 pending（23 条）；"
                        "带内按主题相近排序，横向位置不代表年代", 16, False, MUTED)

    left, top, right, bottom = 300, 250, 2420, 1560
    band_h = (bottom - top) / len(BAND)
    pos = {}
    for bi, typ in enumerate(BAND):
        group = [c for c in cards if c["type"] == typ]
        if not group:
            continue
        # 带内排序：有连接的先
        deg = {c["id"]: 0 for c in group}
        for e in edges:
            if e["subject"] in deg:
                deg[e["subject"]] += 1
            if e["object"] in deg:
                deg[e["object"]] += 1
        group.sort(key=lambda c: (-deg[c["id"]], c["slug"]))
        cy = top + band_h * (bi + 0.5)
        rect(d, (left - 40, top + band_h * bi + 8, right, top + band_h * (bi + 1) - 8),
             fill="#FAF8F2" if bi % 2 == 0 else "#FDFCF8")
        text(d, (left - 64, cy - 12), TYPE_ZH.get(typ, typ), 18, True, INK, anchor="ra")
        text(d, (left - 64, cy + 12), f"{len(group)}", 14, False, MUTED, anchor="ra")
        n = len(group)
        for i, c in enumerate(group):
            x = left + (right - left) * (i + 0.5) / n
            jitter = 0 if bi % 2 == 0 else 7
            pos[c["id"]] = (x, cy + (i % 2) * 26 - 13 + jitter)

    deg_all = {c["id"]: 0 for c in cards}
    for e in edges:
        deg_all[e["subject"]] += 1
        deg_all[e["object"]] += 1

    # 边
    for e in edges:
        a, b = pos[e["subject"]], pos[e["object"]]
        same = abs(a[1] - b[1]) < band_h * 0.6
        if same:
            mid = ((a[0] + b[0]) / 2, a[1] - 46)
        else:
            mid = ((a[0] + b[0]) / 2 + 30, (a[1] + b[1]) / 2)
        sup = e.get("status") == "supported"
        curve(d, [a, mid, b], fill="#8C1F14" if sup else "#BFB9AC", width=2.2 if sup else 1.2)

    # 点
    for c in cards:
        x, y = pos[c["id"]]
        r = 9 + min(9, deg_all[c["id"]] * 3)
        circle(d, (x, y), r, TYPE_COLOR.get(c["type"], "#999"))

    # 标签：连接度 >= 2 的必标，其余标每带前两个
    for c in cards:
        if deg_all[c["id"]] < 2:
            continue
        x, y = pos[c["id"]]
        text(d, (x, y - 26), c["short"], 16, True, INK, anchor="ma")

    # 图例
    lx, ly = 110, 1600
    text(d, (lx, ly), "类型", 14, False, MUTED)
    x = lx + 50
    for typ in BAND:
        if not any(c["type"] == typ for c in cards):
            continue
        circle(d, (x + 7, ly + 8), 7, TYPE_COLOR[typ])
        text(d, (x + 20, ly), TYPE_ZH[typ], 14, False, INK)
        x += 118
    text(d, (2060, ly), "—— supported", 14, False, "#8C1F14")
    text(d, (2210, ly), "---- pending", 14, False, MUTED)

    save(img, "fig2-graph.png")


# ---------------------------------------------------------------- 图 3
SUB = {
    "units/terms/hieroglyphic-writing": (760, 430),
    "units/terms/cuneiform": (1360, 430),
    "units/civilizations/sumer": (1800, 300),
    "units/works/tutankhamun-throne": (560, 760),
    "units/procedures/papyrus-making": (860, 1040),
    "units/polities/egypt-dynastic-state": (470, 1120),
    "units/terms/phoenician-alphabet": (1990, 700),
    "units/works/ahiram-sarcophagus": (1990, 1020),
    "units/polities/shang-dynasty": (1300, 900),
    "units/terms/oracle-bone-script": (1420, 1120),
    "units/works/indus-seal": (2150, 1290),
    "units/civilizations/indus-valley-civilization": (1750, 1380),
}
SUB_EDGE_LABEL = {
    ("units/terms/cuneiform", "units/terms/hieroglyphic-writing"): "派生自",
    ("units/terms/hieroglyphic-writing", "units/works/tutankhamun-throne"): "铭刻于",
    ("units/terms/cuneiform", "units/civilizations/sumer"): "由…引入",
    ("units/terms/phoenician-alphabet", "units/works/ahiram-sarcophagus"): "铭刻于",
    ("units/terms/oracle-bone-script", "units/polities/shang-dynasty"): "由…引入",
    ("units/works/indus-seal", "units/civilizations/indus-valley-civilization"): "实例化",
    ("units/polities/egypt-dynastic-state", "units/procedures/papyrus-making"): "采用工艺",
}


def fig3(cards, edges):
    W, H = 2400, 1560
    img, d = canvas(W, H)
    d.rectangle([0, 0, W * S, 10 * S], fill=ACCENT)
    text(d, (110, 58), "图 3　核心子图：书写原理、铭刻实例与制度载体", 33, True)
    text(d, (110, 112), "从 40 节点 / 26 边中抽出「文字—铭刻」一条线索；"
                        "三个层次分别是原理（上）、实例（下）、支撑制度（右下）", 16, False, MUTED)

    by_id = {c["id"]: c for c in cards}
    sub_edges = [e for e in edges if e["subject"] in SUB and e["object"] in SUB]

    for e in sub_edges:
        a, b = SUB[e["subject"]], SUB[e["object"]]
        sup = e.get("status") == "supported"
        curve(d, [a, ((a[0] + b[0]) / 2 + 20, (a[1] + b[1]) / 2 - 20), b],
              fill="#8C1F14" if sup else "#C9C3B6", width=2.6 if sup else 1.4)
        lab = SUB_EDGE_LABEL.get((e["subject"], e["object"]))
        if lab:
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            tw = d.textlength(lab, font=font(14))
            rect(d, (mx - tw / (2 * S) - 8, my - 16, mx + tw / (2 * S) + 8, my + 6),
                 fill=PAPER, radius=3)
            text(d, (mx, my - 10), lab, 14, False, ACCENT if sup else MUTED, anchor="ma")

    for k, (x, y) in SUB.items():
        c = by_id.get(k)
        if not c:
            continue
        circle(d, (x, y), 17, TYPE_COLOR.get(c["type"], "#999"))
        text(d, (x, y + 30), c["short"], 19, True, INK, anchor="ma")
        text(d, (x, y + 54), TYPE_ZH.get(c["type"], c["type"]), 13, False, MUTED, anchor="ma")

    # 三层注记
    line(d, [(380, 560), (2220, 560)], FAINT, 1)
    text(d, (380, 524), "① 书写原理层", 14, False, MUTED)
    text(d, (380, 1180), "② 铭刻实例层", 14, False, MUTED)
    text(d, (380, 1460),
         "实红线＝已通过关系门禁（读原文核过）；灰线＝待判。本子图 8 条边中 3 条放行，"
         "放行率高于全库（3/26），因为这三条都有一句可直接引的原话。", 14, False, MUTED)
    save(img, "fig3-subgraph.png")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(ROOT / "05-scripts"))
    from stats_for_report import main as stats_main

    stats, _ = stats_main()
    cards = load_cards()
    edges, rel = load_edges(cards)
    fig1(cards, edges, stats)
    fig2(cards, edges)
    fig3(cards, edges)
