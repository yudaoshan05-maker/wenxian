#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""状态派生（手册 6.4 / P5）。状态不手填。

    逐陈述 claim → 证据 → 字段状态 → 整卡取最低

用法：
    python 05-scripts/status.py            # 只报告差异
    python 05-scripts/status.py --fix      # 回写派生状态
    python 05-scripts/status.py --check    # 不一致返回 1
    python 05-scripts/status.py --strict   # 支持未核准也返回 1

本脚本只做派生，不判语义：support_review 必须由 Agent 写在 _review.yml。
没有判读 = 支持待核 = unverified。这不是 bug，是 6.4 的第一个条件。
"""
import argparse
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "03-knowledge" / "units"
EVID = ROOT / "03-knowledge" / "evidence"
REVIEW = EVID / "_review.yml"
QUAR = ROOT / "04-processing" / "catalog" / "_quarantine.yml"


def split(t):
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", t, re.S)
    return (yaml.safe_load(m.group(1)) or {}), m.group(2)


def dump(fm, body):
    return "---\n" + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=200) + "---\n\n" + body


def load_reviews():
    if not REVIEW.exists():
        return {}, False
    d = yaml.safe_load(REVIEW.read_text(encoding="utf-8")) or {}
    pending = bool(d.pop("pending", False))
    return d, pending


def evidence_rows(f):
    out = []
    if not f.exists():
        return out
    for line in f.read_text(encoding="utf-8").split("\n"):
        if not line.startswith("| evd-"):
            continue
        c = [x.strip() for x in line.strip("|").split("|")]
        if len(c) == 9:
            out.append({"id": c[0], "ku": c[1], "field": c[2], "source": c[3],
                        "span": c[4], "quote": c[5], "scope": c[6], "group": c[7]})
    return out


def derive(rows, reviews):
    """返回 (evidence_status, confidence, 细节)。"""
    if not rows:
        return "unverified", "low", {"reason": "无证据行"}
    supported, pending, groups = 0, 0, set()
    for r in rows:
        rv = reviews.get(r["id"]) or {}
        if rv.get("reviewed") and rv.get("support_review") == "confirmed" \
                and rv.get("stance", "supports") == "supports":
            supported += 1
            groups.add(r["group"])
        else:
            pending += 1
    if supported == 0:
        return "unverified", "low", {"reason": "支持关系未核准", "pending": pending}
    if pending:
        return "unverified", "low", {"reason": f"仍有 {pending} 行待核", "pending": pending}
    if len(groups) >= 2:
        return "partially_verified", "high", {"groups": len(groups)}
    return "source_backed", "medium", {"groups": len(groups)}


ABSENT = ("本章未给", "未给", "未载", "不适用", "未提及", "未说明", "未讨论", "无从")


def body_fields(body, with_absent=False):
    """正文字段集合；with_absent=True 时同时返回「来源沉默」字段。

    来源沉默（「本章未给」）不需要引文：它陈述的是**来源没有说**，
    证据是整章的覆盖，而不是一句话。这类字段不参与「字段无证据」判定，
    否则每张卡都会因为诚实写了「未给」而被判 unverified。
    """
    fields, absent = set(), set()
    for m in re.finditer(r"(?m)^\*\*([A-Za-z_]+)\*\*\s*[：:]\s*([^\n]*(?:\n(?!\*\*|#).*)*)", body):
        f, txt = m.group(1), m.group(2)
        fields.add(f)
        if any(k in txt for k in ABSENT):
            absent.add(f)
    return (fields, absent) if with_absent else fields


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fix", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    reviews, pending_flag = load_reviews()
    quar = set()
    if QUAR.exists():
        for c in (yaml.safe_load(QUAR.read_text(encoding="utf-8")) or {}).get("cards", []):
            quar.add(c["slug"])

    diff, uncovered, stats = [], 0, Counter()
    for f in sorted(UNITS.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        fm, body = split(f.read_text(encoding="utf-8"))
        rows = evidence_rows(EVID / f.parent.name / f"{f.stem}.md")
        st, conf, why = derive(rows, reviews)
        stats[st] += 1
        if fm.get("evidence_status") != st or fm.get("confidence") != conf:
            diff.append((f, fm, body, st, conf, why))
        flds, absent = body_fields(body, with_absent=True)
        miss = flds - {r["field"] for r in rows} - absent
        if miss and rows:
            uncovered += len(miss)
            print(f"  · {f.stem}: {len(miss)} 个正文字段无证据行 → {sorted(miss)[:4]}")

    # 判读覆盖率必须按「证据行」算，不能按 _review.yml 的条目数算：
    # 条目数只回答「写了多少条判读」，行数才回答「403 行里判了几成」。
    # 旧版报「已核 52 / 总 52」，读者会当成 100%——这正是账目口径错的典型。
    all_rows, known = 0, set()
    for f in EVID.rglob("*.md"):
        if f.name.startswith("_"):
            continue
        for line in f.read_text(encoding="utf-8").split("\n"):
            if line.startswith("| evd-"):
                eid = line.split("|")[1].strip()
                known.add(eid)
                all_rows += 1
    judged = sum(1 for r in reviews.values() if r.get("reviewed"))
    conf_rows = sum(1 for k, r in reviews.items() if k in known and r.get("support_review") == "confirmed")
    orphan = sorted(set(reviews) - known)
    print(f"\n证据判读：证据表共 {all_rows} 行；已判读 {judged} 行"
          f"（{judged / all_rows:.0%}），其中 confirmed {conf_rows} 行；"
          f"未判读 {max(0, all_rows - judged)} 行按手册 6.4 缺省 pending")
    if orphan:
        print(f"  · _review.yml 有 {len(orphan)} 条无对应证据行：{orphan[:4]}")
    print("派生分布：" + "、".join(f"{k} {v}" for k, v in stats.most_common()))
    print(f"与卡上现值不一致：{len(diff)} 张" + (f"；正文字段无证据：{uncovered} 处" if uncovered else ""))
    for f, fm, body, st, conf, why in diff[:6]:
        old = fm.get("evidence_status") or "（无）"
        print(f"  {f.stem}: {old} → {st}  {why}")

    if a.fix:
        for f, fm, body, st, conf, why in diff:
            fm["evidence_status"] = st
            fm["confidence"] = conf
            f.write_text(dump(fm, body), encoding="utf-8")
        print(f"\n已回写 {len(diff)} 张。")
    if a.check and diff:
        return 1
    if a.strict and (pending_flag or not reviews):
        print("\n--strict：仍有未核准的支持关系。")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
