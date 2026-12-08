#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把「机器提案」与「人工阅读清单」逐条对账。

手册第十四节的铁律是：脚本不判语义。所以这个脚本**不判**谁对，只做三件事：

  1. 机器说该建、人没读到的（误纳 / 漏读）
  2. 人读到、机器没提案的（漏抽）
  3. 两边都提到但类型不一致的（判型分歧）

它取代"看报告凭印象说召回率大概多少"的做法：每次跑都出同样的三个数。

用法：
  python 05-scripts/audit_reading.py --workdir 2026-12-07-早期文明
  python 05-scripts/audit_reading.py --workdir <批次> --inventory <清单.yml>
"""
import argparse
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "04-processing" / "reports"

# 归一化时剥掉的类名尾巴。只剥"类型词"，不剥实义字：
# 「苏美尔文明」与「苏美尔」指同一个文明体，「文明」是类型词；
# 而「三排桨座战船」里的「战船」是实义，剥了就把两艘船混成一艘。
CLASS_TAIL = ("文明", "文化", "王朝", "朝", "人", "体系", "系统", "工艺", "技术")
PUNCT = re.compile(r"[《》〈〉\[\]【】\s·・、,，.。:：;；'\"“”‘’\-—–_/]")
FIG = re.compile(r"^图\s*\d+(\.\d+)?\s*[:：]\s*")
# 括注要**连内容一起去掉**：「瓮棺（Umfield）文化」与「瓮棺文化」是同一个对象，
# 只删括号会留下 Umfield，两条永远对不上。
PAREN = re.compile(r"[（(][^）)]*[）)]")


def norm(s):
    """归一：去图注前缀、去括注、去标点、剥类型词尾巴。"""
    s = str(s or "").strip()
    s = FIG.sub("", s)
    s = PAREN.sub("", s)
    s = PUNCT.sub("", s)
    changed = True
    while changed and len(s) > 2:
        changed = False
        for t in CLASS_TAIL:
            if s.endswith(t) and len(s) - len(t) >= 2:
                s = s[: -len(t)]
                changed = True
                break
    return s


def load_inventory(path):
    d = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    items = d.get("items") or []
    for it in items:
        it["_norm"] = norm(it["surface"])
    return d, items


def load_candidates(wd):
    p = REPORTS / wd / "candidates.json"
    if not p.exists():
        sys.exit(f"缺 {p.relative_to(ROOT)}；先跑 adapt.py run")
    d = json.loads(p.read_text(encoding="utf-8"))
    cs = d.get("candidates") or []
    for c in cs:
        c["_norm"] = norm(c.get("surface"))
    return d, cs


def load_labels(wd):
    """人工标签：碎片/泛称/错判只能人分，脚本读标签但不生成标签。"""
    p = REPORTS / wd / "accept-labels.yml"
    if not p.exists():
        return {"polluted": {}, "fragments": [], "generic": {}, "misjudged": {}, "human_miss": {}}
    d = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    return {
        "polluted": d.get("polluted") or {},
        "fragments": d.get("fragments") or [],
        "generic": d.get("generic") or {},
        "misjudged": d.get("misjudged") or {},
        "human_miss": d.get("human_miss") or {},
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workdir", required=True)
    ap.add_argument("--inventory", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()

    inv_path = Path(a.inventory) if a.inventory else REPORTS / a.workdir / "reading-inventory.yml"
    if not inv_path.is_absolute():
        inv_path = ROOT / inv_path
    meta, inv = load_inventory(inv_path)
    cand, cs = load_candidates(a.workdir)

    accept = [c for c in cs if c.get("decision") == "accept"]
    hold = [c for c in cs if c.get("decision") == "hold"]

    inv_by_norm = {}
    for it in inv:
        inv_by_norm.setdefault(it["_norm"], it)

    acc_by_norm = {}
    for c in accept:
        acc_by_norm.setdefault(c["_norm"], c)
    hold_by_norm = {}
    for c in hold:
        hold_by_norm.setdefault(c["_norm"], c)

    # ── 1. 判定 ──
    hit_acc, hit_hold, missed, type_diff, weak_hit = [], [], [], [], []
    for it in inv:
        n = it["_norm"]
        c = acc_by_norm.get(n)
        if c:
            hit_acc.append((it, c))
            if (it.get("type") or "") != (c.get("type") or ""):
                type_diff.append((it, c))
            if (it.get("sub_type") or "") != (c.get("sub_type") or ""):
                if not c.get("sub_type"):
                    type_diff.append((it, c))
            if it.get("strength") == "weak":
                weak_hit.append(it)
            continue
        h = hold_by_norm.get(n)
        if h:
            hit_hold.append((it, h))
            continue
        missed.append(it)

    false_pos = [c for c in accept if c["_norm"] not in inv_by_norm]

    # ── 误纳再分桶：碎片/泛称/错判的修法完全不同，不能都算"机器多说了" ──
    lab = load_labels(a.workdir)
    buckets = {"polluted": [], "fragments": [], "generic": [], "misjudged": [], "unlabeled": []}
    for c in false_pos:
        s = c["surface"]
        if s in lab["polluted"]:
            buckets["polluted"].append(c)
        elif s in lab["fragments"]:
            buckets["fragments"].append(c)
        elif s in lab["generic"]:
            buckets["generic"].append(c)
        elif s in lab["misjudged"]:
            buckets["misjudged"].append(c)
        else:
            buckets["unlabeled"].append(c)

    # ── 2. 近似但不同（同指边界，脚本不判） ──
    near = []
    for it in inv:
        for c in accept:
            if it["_norm"] == c["_norm"]:
                continue
            if it["_norm"] and c["_norm"] and (
                it["_norm"] in c["_norm"] or c["_norm"] in it["_norm"]
            ):
                near.append((it, c))

    total = len(inv)
    prec = len(hit_acc) / len(accept) * 100 if accept else 0
    rec = len(hit_acc) / total * 100 if total else 0
    rec_all = (len(hit_acc) + len(hit_hold)) / total * 100 if total else 0

    L = []
    L.append(f"# 机器提案 vs 人工阅读 · {a.workdir}")
    L.append("")
    L.append(f"- 材料：`{cand.get('source')}`")
    L.append(f"- 机器：候选 {len(cs)}（采纳 {len(accept)} / 挂起 {len(hold)}）")
    L.append(f"- 人工阅读清单：{total} 条（strong {sum(1 for i in inv if i.get('strength')=='strong')}"
             f" / weak {sum(1 for i in inv if i.get('strength')=='weak')}）")
    L.append("")
    L.append("> 本脚本不判语义，只对账。它回答三个问题：机器多说了什么、少说了什么、说岔了什么。")
    L.append("")
    L.append("## 一、四个数")
    L.append("")
    L.append("| 指标 | 值 | 含义 |")
    L.append("|---|---|---|")
    L.append(f"| 采纳精确率 | **{len(hit_acc)}/{len(accept)} = {prec:.0f}%** | 采纳的条目里，人读完也认为该建的占比 |")
    L.append(f"| 采纳召回率 | **{len(hit_acc)}/{total} = {rec:.0f}%** | 人工清单里，被机器采纳到的占比 |")
    L.append(f"| 提案召回率 | **{len(hit_acc)+len(hit_hold)}/{total} = {rec_all:.0f}%** | 放宽到「机器至少在池子里提过」 |")
    L.append(f"| 判型分歧 | **{len(type_diff)} 条** | 两边都提到，但 type/sub_type 不一致 |")
    L.append("")
    L.append(f"采纳里非对象 **{len(false_pos)} 条**（构成见第三节）；"
             f"人工清单里机器从未提案 **{len(missed)} 条**；"
             f"两边近似但归一后不等（同指待判）**{len(near)} 对**。")
    L.append("")

    L.append("## 二、机器从未提案的（漏抽）")
    L.append("")
    L.append("| 对象 | 人判类型 | 行 | 强弱 | 原文为何必须收 |")
    L.append("|---|---|---|---|---|")
    for it in missed:
        L.append(f"| {it['surface']} | {it.get('type')}.{it.get('sub_type') or '-'} | L{it.get('line','?')} "
                 f"| {it.get('strength')} | {str(it.get('note',''))[:60]} |")
    L.append("")

    L.append("## 三、采纳的 74 条到底由什么组成")
    L.append("")
    L.append("四种毛病修法不同，所以必须分开数：碎片修抽取边界，泛称修判型要件，"
             "错判修判据，表面污染则是切分问题。")
    L.append("")
    L.append("| 类 | 条数 | 修哪一层 | 例 |")
    L.append("|---|---|---|---|")
    L.append(f"| 命中（与清单逐条对应） | {len(hit_acc)} | — | 楔形文字、龙山文化 |")
    L.append(f"| 表面污染（同一对象，被切坏） | {len(buckets['polluted'])} | 抽取边界 | 图 2.01: 奥贝德碗、流线型象形文字 |")
    L.append(f"| 纯句子碎片 | {len(buckets['fragments'])} | 抽取边界 | 每个城邦、证明印度河流域 |")
    L.append(f"| 泛称／普通名词 | {len(buckets['generic'])} | 判型要件 | 陶壶、硬币、座椅 |")
    L.append(f"| 判错（对象/类型/同指） | {len(buckets['misjudged'])} | 判据 | 镂空雕刻→person.ruler |")
    L.append(f"| 未标（含人漏读） | {len(buckets['unlabeled'])} | 交人 | — |")
    L.append("")

    L.append("### 3.1 表面污染")
    L.append("")
    L.append("| 机器采纳 | 说明 |")
    L.append("|---|---|")
    for c in buckets["polluted"]:
        L.append(f"| {c['surface']} | {lab['polluted'][c['surface']]} |")
    L.append("")

    L.append("### 3.2 纯句子碎片")
    L.append("")
    if buckets["fragments"]:
        L.append("　".join(f"`{c['surface']}`" for c in buckets["fragments"]))
    else:
        L.append("- 无。")
    L.append("")

    L.append("### 3.3 泛称／普通名词")
    L.append("")
    L.append("| 机器采纳 | 说明 |")
    L.append("|---|---|")
    for c in buckets["generic"]:
        L.append(f"| {c['surface']} | {lab['generic'][c['surface']]} |")
    L.append("")

    L.append("### 3.4 判错")
    L.append("")
    L.append("| 机器采纳 | 机器判型 | 实际是什么 |")
    L.append("|---|---|---|")
    for c in buckets["misjudged"]:
        mt, why = lab["misjudged"][c["surface"]]
        L.append(f"| {c['surface']} | {mt} | {why} |")
    L.append("")

    if buckets["unlabeled"]:
        L.append("### 3.5 未标（须人补标签或补进阅读清单）")
        L.append("")
        L.append("| 机器采纳 | 机器判型 | 行 |")
        L.append("|---|---|---|")
        for c in buckets["unlabeled"]:
            L.append(f"| {c['surface']} | {c.get('type')}.{c.get('sub_type') or '-'} | "
                     f"L{(c.get('lines') or ['?'])[0]} |")
        L.append("")

    L.append("## 四、判型分歧（两边都提到，类型不同）")
    L.append("")
    L.append("| 对象 | 人判 | 机器判 | 行 |")
    L.append("|---|---|---|---|")
    for it, c in type_diff:
        if it.get("sub_type") or c.get("sub_type"):
            if (it.get("type") or "") == (c.get("type") or "") and c.get("sub_type"):
                continue
        L.append(f"| {it['surface']} | {it.get('type')}.{it.get('sub_type') or '-'} | "
                 f"{c.get('type')}.{c.get('sub_type') or '-'} | L{it.get('line','?')} |")
    L.append("")

    L.append("## 五、机器提到过、但被挂起的（要件缺失 ≠ 不是知识元）")
    L.append("")
    L.append("| 对象 | 人判类型 | 机器挂起理由 |")
    L.append("|---|---|---|")
    for it, h in hit_hold:
        L.append(f"| {it['surface']} | {it.get('type')}.{it.get('sub_type') or '-'} | {str(h.get('reason',''))[:70]} |")
    L.append("")

    L.append("## 六、近似但不同（脚本不判同指，交人）")
    L.append("")
    if near:
        L.append("| 人工清单 | 机器采纳 | 关系 |")
        L.append("|---|---|---|")
        for it, c in near[:40]:
            rel = "包含" if it["_norm"] in c["_norm"] else "被包含"
            L.append(f"| {it['surface']} | {c['surface']} | {rel} |")
    else:
        L.append("- 无。")
    L.append("")

    out = Path(a.out) if a.out else REPORTS / a.workdir / "reading-vs-machine.md"
    if not out.is_absolute():
        out = ROOT / out
    out.write_text("\n".join(L), encoding="utf-8")
    print(f"采纳 {len(accept)} · 精确率 {prec:.0f}% · 召回率 {rec:.0f}%"
          f" · 判型分歧 {len(type_diff)} · 误纳 {len(false_pos)} · 漏抽 {len(missed)}")
    print(f"报告：{out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
