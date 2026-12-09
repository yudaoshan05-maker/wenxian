#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""批量落盘器（1.3.7 第 2 章扩容用）。

    python 05-scripts/render_batch.py --data 05-scripts/_batch_136_w1.py --dry-run
    python 05-scripts/render_batch.py --data 05-scripts/_batch_136_w1.py

数据模块只放**人已经裁定好的内容**：字段值、原书引文、关系、准入四问。
本脚本不做任何语义判断，只做四件事：
  1. 按固定版式渲染 `03-knowledge/units/<dir>/<slug>.md`
  2. 按固定版式渲染 `03-knowledge/evidence/<dir>/<slug>.md`
  3. 把台账条目的 status/card/admission/reason 落成数据里写的样子
  4. 打印改动清单，供人复核

为什么要把"裁定"写进数据而不让脚本推：手册 619 行要求有卡必有 admit 记录，
四问是人的判断。脚本只负责不把它抄错、不漏字段。
"""
import argparse
import importlib.util
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "03-knowledge" / "units"
EVID = ROOT / "03-knowledge" / "evidence"
CATALOG = ROOT / "04-processing" / "catalog"
# 来源画像：由 --chapter 选择，默认保持第 2 章行为不变（向后兼容）。
CHAPTERS = {
    "ch01": {"chapter": "ch01", "zh": "史前时代",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 1 章〈史前时代〉.",
             "note": "精读小节提取知识元（1.3.8 第 1 章样板）"},
    "ch02": {"chapter": "ch02", "zh": "早期文明",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 2 章〈早期文明〉.",
             "note": "建卡（台账 defer 转 build，1.3.7 扩容）"},
    "ch03": {"chapter": "ch03", "zh": "古典时期和早期拜占庭",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 3 章〈古典时期和早期拜占庭〉.",
             "note": "精读小节提取知识元（1.3.10 第 3 章样板）"},
    "ch04": {"chapter": "ch04", "zh": "中世纪欧洲和伊斯兰世界",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 4 章〈中世纪欧洲和伊斯兰世界〉.",
             "note": "精读小节提取知识元（1.3.11 第 4 章）"},
    "ch05": {"chapter": "ch05", "zh": "亚洲、非洲和美洲",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 5 章〈亚洲、非洲和美洲〉.",
             "note": "精读小节提取知识元（1.3.11 第 5 章）"},
    "ch06": {"chapter": "ch06", "zh": "欧洲文艺复兴与奥斯曼帝国",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 6 章〈欧洲文艺复兴与奥斯曼帝国〉.",
             "note": "精读小节提取知识元（1.3.12 第 6 章；字段全用受控组）"},
    "ch07": {"chapter": "ch07", "zh": "文化的交汇",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 7 章〈文化的交汇〉.",
             "note": "精读小节提取知识元（1.3.13 第 7 章；字段全用受控组）"},
    "ch08": {"chapter": "ch08", "zh": "欧洲与美国的工业革命",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 8 章〈欧洲与美国的工业革命〉.",
             "note": "精读小节提取知识元（1.3.14 第 8 章；字段全用受控组）"},
    "ch09": {"chapter": "ch09", "zh": "博览会时代：英国",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 9 章〈博览会时代：英国〉.",
             "note": "精读小节提取知识元（1.3.15 第 9 章；字段全用受控组）"},
    "ch10": {"chapter": "ch10", "zh": "手工艺理想与艺术运动：英国及其他地区",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 10 章〈手工艺理想与艺术运动：英国及其他地区〉.",
             "note": "精读小节提取知识元（1.3.18 第 10 章；字段全用受控组）"},
    "ch11": {"chapter": "ch11", "zh": "博览会时代：英国之外的欧洲",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 11 章〈博览会时代：英国之外的欧洲〉.",
             "note": "精读小节提取知识元（1.3.18 第 11 章；字段全用受控组）"},
    "ch12": {"chapter": "ch12", "zh": "新艺术和装饰的冲动",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 12 章〈新艺术和装饰的冲动〉.",
             "note": "精读小节提取知识元（1.3.18 第 12 章；字段全用受控组）"},
    "ch13": {"chapter": "ch13", "zh": "美国",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 13 章〈美国〉.",
             "note": "精读小节提取知识元（1.3.18 第 13 章；字段全用受控组）"},
    "ch14": {"chapter": "ch14", "zh": "加拿大、澳大利亚和新西兰",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 14 章〈加拿大、澳大利亚和新西兰〉.",
             "note": "精读小节提取知识元（1.3.18 第 14 章；字段全用受控组）"},
    "ch15": {"chapter": "ch15", "zh": "其他各个地区的初步工业化",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 15 章〈其他各个地区的初步工业化〉.",
             "note": "精读小节提取知识元（1.3.18 第 15 章；字段全用受控组）"},
    "ch16": {"chapter": "ch16", "zh": "亚非地区及前工业化国家",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 16 章〈亚非地区及前工业化国家〉.",
             "note": "精读小节提取知识元（1.3.18 第 16 章；字段全用受控组）"},
    "ch17": {"chapter": "ch17", "zh": "欧美现代设计",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 17 章〈欧美现代设计〉.",
             "note": "精读小节提取知识元（1.3.18 第 17 章；字段全用受控组）"},
    "ch18": {"chapter": "ch18", "zh": "先锋派的艺术与文学",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 18 章〈先锋派的艺术与文学〉.",
             "note": "精读小节提取知识元（1.3.18 第 18 章；字段全用受控组）"},
    "ch19": {"chapter": "ch19", "zh": "第一次世界大战",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 19 章〈第一次世界大战〉.",
             "note": "精读小节提取知识元（1.3.18 第 19 章；字段全用受控组）"},
    "ch20": {"chapter": "ch20", "zh": "苏联",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 20 章〈苏联〉.",
             "note": "精读小节提取知识元（1.3.18 第 20 章；字段全用受控组）"},
    "ch21": {"chapter": "ch21", "zh": "魏玛德国",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 21 章〈魏玛德国〉.",
             "note": "精读小节提取知识元（1.3.18 第 21 章；字段全用受控组）"},
    "ch22": {"chapter": "ch22", "zh": "法国",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 22 章〈法国〉.",
             "note": "精读小节提取知识元（1.3.18 第 22 章；字段全用受控组）"},
    "ch23": {"chapter": "ch23", "zh": "英国",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 23 章〈英国〉.",
             "note": "精读小节提取知识元（1.3.18 第 23 章；字段全用受控组）"},
    "ch24": {"chapter": "ch24", "zh": "西欧与南欧",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 24 章〈西欧与南欧〉.",
             "note": "精读小节提取知识元（1.3.18 第 24 章；字段全用受控组）"},
    "ch25": {"chapter": "ch25", "zh": "中欧和东欧",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 25 章〈中欧和东欧〉.",
             "note": "精读小节提取知识元（1.3.18 第 25 章；字段全用受控组）"},
    "ch26": {"chapter": "ch26", "zh": "斯堪的纳维亚",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 26 章〈斯堪的纳维亚〉.",
             "note": "精读小节提取知识元（1.3.18 第 26 章；字段全用受控组）"},
    "ch27": {"chapter": "ch27", "zh": "意大利、德国、苏联和葡萄牙",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 27 章〈意大利、德国、苏联和葡萄牙〉.",
             "note": "精读小节提取知识元（1.3.18 第 27 章；字段全用受控组）"},
    "ch28": {"chapter": "ch28", "zh": "美国",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 28 章〈美国〉.",
             "note": "精读小节提取知识元（1.3.18 第 28 章；字段全用受控组）"},
    "ch29": {"chapter": "ch29", "zh": "拉丁美洲：古巴、墨西哥和巴西",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 29 章〈拉丁美洲：古巴、墨西哥和巴西〉.",
             "note": "精读小节提取知识元（1.3.18 第 29 章；字段全用受控组）"},
    "ch30": {"chapter": "ch30", "zh": "拉丁美洲：智利、阿根廷",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 30 章〈拉丁美洲：智利、阿根廷〉.",
             "note": "精读小节提取知识元（1.3.18 第 30 章；字段全用受控组）"},
    "ch31": {"chapter": "ch31", "zh": "英联邦国家：加拿大、澳大利亚和新西兰",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 31 章〈英联邦国家：加拿大、澳大利亚和新西兰〉.",
             "note": "精读小节提取知识元（1.3.18 第 31 章；字段全用受控组）"},
    "ch32": {"chapter": "ch32", "zh": "近东及中东地区",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 32 章〈近东及中东地区〉.",
             "note": "精读小节提取知识元（1.3.18 第 32 章；字段全用受控组）"},
    "ch33": {"chapter": "ch33", "zh": "非洲",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 33 章〈非洲〉.",
             "note": "精读小节提取知识元（1.3.18 第 33 章；字段全用受控组）"},
    "ch34": {"chapter": "ch34", "zh": "亚洲：印度、缅甸及其他地区",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 34 章〈亚洲：印度、缅甸及其他地区〉.",
             "note": "精读小节提取知识元（1.3.18 第 34 章；字段全用受控组）"},
    "ch35": {"chapter": "ch35", "zh": "亚洲：中国和暹罗",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 35 章〈亚洲：中国和暹罗〉.",
             "note": "精读小节提取知识元（1.3.18 第 35 章；字段全用受控组）"},
    "ch36": {"chapter": "ch36", "zh": "亚洲：日本",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 36 章〈亚洲：日本〉.",
             "note": "精读小节提取知识元（1.3.18 第 36 章；字段全用受控组）"},
    "ch37": {"chapter": "ch37", "zh": "二战时期",
             "citation": "马格林（Victor Margolin）.《世界设计史》（中译本，第 II 卷）第 37 章〈二战时期〉.",
             "note": "精读小节提取知识元（1.3.18 第 37 章；字段全用受控组）"},
}
CFG = CHAPTERS["ch02"]
DOC_ID = "margolin-world-design-history"
IGROUP = "book_margolin-world-design-history"
TODAY = "2026-12-07"


def load_items(path):
    spec = importlib.util.spec_from_file_location("batch_data", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.ITEMS


def card_title(rel_path):
    """按 `dir/slug` 找目标卡标题；找不到返回 None（调用方据此报错）。"""
    p = UNITS / f"{rel_path}.md"
    if not p.exists():
        return None
    t = p.read_text(encoding="utf-8")
    if not t.startswith("---"):
        return None
    fm = yaml.safe_load(t.split("---", 2)[1]) or {}
    return fm.get("title")


def pred_labels():
    d = yaml.safe_load((ROOT / "01-rules" / "predicates.yml").read_text(encoding="utf-8"))
    zh = {}
    for g in d["groups"]:
        for t in g["types"]:
            zh[t["id"]] = t["name_zh"]
    return zh


DIRS = {
    "person": "persons", "family": "families", "institution": "institutions",
    "polity": "polities", "civilization": "civilizations", "culture": "cultures",
    "place": "places", "building": "buildings", "work": "works",
    "publication": "publications", "archive": "archives", "term": "terms",
    "concept": "concepts", "event": "events", "procedure": "procedures",
}


def unit_rel(target):
    """关系链接必须带类型目录：../../units/<dir>/<slug>.md。"""
    for dirname in sorted(set(DIRS.values())):
        if (UNITS / dirname / f"{target}.md").exists():
            return f"../../units/{dirname}/{target}.md"
    return f"../../units/{target}.md"


def render_card(it, zh, tmap=None):
    d = DIRS[it["type"]]
    import json  # 标题含 ": " 时必须加引号，否则 YAML 按映射解析而报错
    lines = ["---", f"title: {json.dumps(it['title'], ensure_ascii=False)}",
             f"name_en: {json.dumps(it['name_en'], ensure_ascii=False)}",
             f"type: {it['type']}"]
    if it.get("sub_type"):
        lines.append(f"sub_type: {it['sub_type']}")
    lines += ["sources:", f"- citation: {CFG['citation']}",
              f"  location: {it['lines']}", f"  doc_id: {DOC_ID}",
              f"created: '{TODAY}'", "updated:", f"- date: '{TODAY}'",
              f"  note: {CFG['note']}（台账 {it['id']}）"]
    if it.get("aliases"):
        lines.append("aliases:")
        lines += [f"- {a}" for a in it["aliases"]]
    lines += ["status: active", "evidence_status: unverified", "confidence: low", "---", ""]

    body = ["## 描述", "", it["desc"].strip(), "", f"**English:** {it['desc_en'].strip()}",
            "", "## 知识主体", ""]
    for k, v in it["fields"]:
        v = str(v).strip()
        body.append(f"**{k}**: {v}" if "\n" not in v else f"**{k}**:\n{v}")
        body.append("")
    body += ["## 来源语境", "", f"**已核范围**：{it['checked'].strip()}", "",
             f"**范围限制**：{it['limits'].strip()}", "", "## 关系", ""]

    rel_lines, pend_lines = [], []
    for row in it.get("relations") or []:
        pred, target, note = row[0], row[1], row[2]
        given = row[3] if len(row) > 3 else None
        title = given or (tmap or {}).get(target) or card_title(target)
        if title is None:
            raise SystemExit(f"[错误] {it['slug']} 的关系目标不存在且未给标题：{target}")
        label = zh.get(pred) or pred
        rel_lines.append(f"- {label}（{pred}）：[{title}]({unit_rel(target)})。{note}")
    for target, note in it.get("pending") or []:
        title = (tmap or {}).get(target) or (card_title(target) if target else None)
        if title:
            pend_lines.append(f"- [{title}]({unit_rel(target)})：{note}")
        else:
            pend_lines.append(f"- {target or note}：{note if target else ''}".rstrip("："))
    if not rel_lines:
        rel_lines = ["- （本章无可立边的关系：证据不足者见下，未进边表。）"]
    body += rel_lines + [""]
    if pend_lines:
        body += ["### 待定（证据不足，未进边表）", ""] + pend_lines + [""]
    return d, "\n".join(lines) + "\n" + "\n".join(body).rstrip() + "\n"


def render_evidence(it):
    d = DIRS[it["type"]]
    head = [f"# 证据表 · {it['title']}", "",
            f"- `ku_id`: `units/{d}/{it['slug']}`", f"- `source_id`: `{DOC_ID}`",
            f"- `independence_group`: `{IGROUP}`", "",
            "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |",
            "|---|---|---|---|---|---|---|---|---|"]
    rows = []
    for i, row in enumerate(it["evidence"], 1):
        field, line, quote = row[0], row[1], row[2]
        scope = row[3] if len(row) > 3 else "source_claim"
        rows.append(f"| evd-{it['slug']}-{i:03d} | units/{d}/{it['slug']} | {field} | "
                    f"{DOC_ID} | {CFG['chapter']} {line} | {quote} | {scope} | {IGROUP} | — |")
    return d, "\n".join(head + rows) + "\n"


def update_triage(it, batch):
    p = CATALOG / batch / "triage.yml"
    doc = yaml.safe_load(p.read_text(encoding="utf-8"))
    hit = next((x for x in doc["items"] if x["id"] == it["id"]), None)
    if hit is None:
        # 精读新发现的对象：原台账无此条目，按手册 3.1 追加（不覆盖既有行）
        hit = {"id": it["id"], "surface": it.get("surface", it["slug"]),
               "type": it["type"], "sub_type": it.get("sub_type", ""),
               "proposal": it.get("proposal", "hold"), "suggested": it.get("suggested", "build"),
               "score": it.get("score", 0), "confidence": "human", "density": 1,
               "figures": [], "lines": it.get("line_nums", []),
               "section": it.get("section", ""), "status": "build",
               "reason": it["reason"], "merged_into": "", "card": it["slug"],
               "admission": it["admission"]}
        doc["items"].append(hit)
        if "total" in doc.get("meta", {}):
            doc["meta"]["total"] = len(doc["items"])
    hit["status"] = it.get("status", "build")
    hit["card"] = it["slug"] if hit["status"] == "build" else ""
    if it.get("merged_into"):
        hit["merged_into"] = it["merged_into"]
    hit["reason"] = it["reason"]
    hit["admission"] = it["admission"]
    yaml.safe_dump(doc, p.open("w", encoding="utf-8"), allow_unicode=True,
                   sort_keys=False, default_flow_style=False, width=200)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--batch", default="2026-12-07-早期文明")
    ap.add_argument("--chapter", default="ch02", choices=sorted(CHAPTERS))
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    global CFG
    CFG = CHAPTERS[a.chapter]
    items = load_items(Path(a.data))
    zh = pred_labels()
    tmap = {f"{DIRS[i['type']]}/{i['slug']}": i["title"] for i in items}
    print(f"条目 {len(items)}")
    for it in items:
        d, card = render_card(it, zh, tmap)
        _, ev = render_evidence(it)
        cp, ep = UNITS / d / f"{it['slug']}.md", EVID / d / f"{it['slug']}.md"
        print(f"  {it['id']:5s} {it['type']:12s} {it['slug']:28s} -> {d}/ "
              f"{len(it['evidence'])} 证据行 {len(it.get('relations') or [])} 边")
        if a.dry_run:
            continue
        cp.parent.mkdir(parents=True, exist_ok=True)
        ep.parent.mkdir(parents=True, exist_ok=True)
        cp.write_text(card, encoding="utf-8")
        ep.write_text(ev, encoding="utf-8")
    if a.dry_run:
        print("dry-run，未写入")
        return
    for it in items:
        update_triage(it, a.batch)
    print("台账已同步")


if __name__ == "__main__":
    sys.exit(main())
