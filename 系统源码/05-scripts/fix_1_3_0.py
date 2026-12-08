#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""1.3.0 迁移后的对齐修补：
  1) 三个新子类入受控表（procedure.lithic / term.object_class / work.diagram）
  2) 卡片子类按受控表改名（含 dynasty→dynasty_state 等 12 处）
  3) predicates.yml 补 inverse_zh；正文关系行重写为「中文（谓词id）」
  4) 参见节去重（与关系节同一目标只留一处）；待定条目的裸路径换成卡片链接
  5) 证据表引文改为按句截断（不再句中截断）
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "03-knowledge" / "units"
EVID = ROOT / "03-knowledge" / "evidence"
RULES = ROOT / "01-rules"
SOURCES = ROOT / "02-sources" / "margolin-world-design-history"
DIRS = {"person": "persons", "family": "families", "institution": "institutions",
        "polity": "polities", "civilization": "civilizations", "culture": "cultures",
        "place": "places", "building": "buildings", "work": "works",
        "publication": "publications", "archive": "archives", "term": "terms",
        "concept": "concepts", "event": "events", "procedure": "procedures"}

INV_ZH = {"creator_of": "创作者", "author_of": "著者", "commissioner_of": "委托人",
          "builder_of": "建造者", "designer_of": "设计者", "manufacturer_of": "制造者",
          "inventor_of": "发明者", "publisher_of": "刊行者", "has_member": "有成员",
          "founder_of": "创立者", "leader_of": "领导者", "employer_of": "雇主",
          "patron_of": "赞助人", "master_of": "师傅", "ruler_of": "统治者",
          "has_subject": "有臣属", "conqueror_of": "征服者", "successor_of": "继承者",
          "capital_at": "都城所在", "contains_place": "包含地点", "location_of": "处所",
          "originated_from": "起源于", "yields": "出土该物", "has_part": "有部分",
          "hosts_event": "发生地", "has_phase": "有阶段", "source_of": "为…来源",
          "influenced": "影响", "imitated_by": "被模仿", "revives": "复兴",
          "received_from": "得自", "name_source_for": "命名来源", "depicted_in": "被描绘于",
          "represented_by": "被象征", "bears_inscription": "载有铭文",
          "visualized_in": "图示于", "mentions": "提及", "exemplified_by": "例示",
          "has_variant": "有异体", "procedure_used_by": "被采用",
          "introducer_of": "引入者", "contributed_by": "贡献者"}

SUB_MAP = {
 ("civilization", "city_state_network"): "river_valley",
 ("civilization", "urban_civilization"): "river_valley",
 ("person", "archaeologist"): "scholar",
 ("person", "statistician"): "scholar",
 ("place", "archaeological_site"): "site",
 ("place", "riverine_region"): "region",
 ("polity", "dynasty"): "dynasty_state",
 ("procedure", "knapping"): "lithic",
 ("procedure", "metal_casting"): "metalworking",
 ("publication", "series"): "atlas",
 ("term", "artifact_type"): "object_class",
 ("term", "category"): "object_class",
 ("work", "ceramic_vessel"): "vessel",
 ("work", "chart"): "diagram",
 ("work", "composite_weapon"): "weapon",
 ("work", "funerary_monument"): "sculpture",
 ("work", "lithic_tool"): "tool",
}


def split_card(t):
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", t, re.S)
    return (yaml.safe_load(m.group(1)) or {}), m.group(2)


def dump_card(fm, body):
    return "---\n" + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=200) + "---\n\n" + body


def titles():
    out = {}
    for f in UNITS.rglob("*.md"):
        if f.name.startswith("_"):
            continue
        try:
            fm, _ = split_card(f.read_text(encoding="utf-8"))
            out[f.stem] = (fm.get("title", f.stem), f.parent.name)
        except Exception:
            pass
    return out


def add_sub_types():
    p = RULES / "type-rules.yml"
    r = yaml.safe_load(p.read_text(encoding="utf-8"))
    want = {"procedure": {"id": "lithic", "pattern": "(打制|剥片|石核|砍斫|勒瓦卢瓦|石器)"},
            "term": {"id": "object_class", "pattern": "(类别|一类|器物类型|工具类型)"},
            "work": {"id": "diagram", "pattern": "(图|图表|示意图|玫瑰图|极区图)"}}
    for t in r["types"]:
        add = want.get(t["id"])
        if add and add["id"] not in [s["id"] for s in (t.get("sub_types") or [])]:
            t.setdefault("sub_types", []).append(add)
    text = p.read_text(encoding="utf-8")
    body = re.sub(r"(?m)^version:.*\nupdated:.*\n", "", text, count=1) if False else None
    p.write_text("version: 1.3.0\nupdated: 2026-12-07\n" +
                 yaml.safe_dump(r, allow_unicode=True, sort_keys=False, width=140), encoding="utf-8")


def add_inverse_zh():
    p = RULES / "predicates.yml"
    d = yaml.safe_load(p.read_text(encoding="utf-8"))
    for g in d["groups"]:
        for t in g["types"]:
            if t["inverse"] == t["id"]:
                t["inverse_zh"] = t["name_zh"]
            else:
                t["inverse_zh"] = INV_ZH.get(t["inverse"], t["inverse"])
    p.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=120), encoding="utf-8")
    m = {}
    for g in d["groups"]:
        for t in g["types"]:
            m[t["id"]] = t["name_zh"]
            m[t["inverse"]] = t["inverse_zh"]
    return m


def re_truncate(text, limit=160):
    text = text.strip()
    if len(text) <= limit:
        return text
    cut = text.rfind("。", 0, limit)
    if cut < 40:
        cut = limit
        return text[:cut] + "……"
    return text[:cut + 1] + "……"


def main():
    add_sub_types()
    zhmap = add_inverse_zh()
    T = titles()
    n_sub = n_rel = n_see = n_evd = 0

    for f in sorted(UNITS.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        fm, body = split_card(f.read_text(encoding="utf-8"))
        slug, typ = f.stem, fm["type"]

        # 子类改名
        old = fm.get("sub_type")
        new = SUB_MAP.get((typ, old))
        if new and new != old:
            fm["sub_type"] = new
            n_sub += 1

        # 关系行重写：从 frontmatter 无法再取（已删），改从正文解析后按 id 换中文
        def fix_rel(m):
            nonlocal n_rel
            label, pid, title, path = m.group(1), m.group(2), m.group(3), m.group(4)
            proper = zhmap.get(pid)
            if proper and proper != label:
                n_rel += 1
                return f"- {proper}（{pid}）：[{title}]({path})"
            return m.group(0)

        body = re.sub(r"(?m)^-\s+([^（\n]{1,16})（([a-z_]+)）：\[([^\]]+)\]\(([^)]+)\)",
                      fix_rel, body)

        # 待定条目：裸路径 → 链接
        def fix_weak(m):
            p = m.group(1)
            stem = Path(p).stem
            if stem in T:
                t, d = T[stem]
                return f"- [{t}](../../units/{d}/{stem}.md)"
            return m.group(0)

        body = re.sub(r"(?m)^-\s+(\.\./\.\./units/[a-z]+/[a-z0-9-]+\.md)", fix_weak, body)

        # 参见去重
        if "### 参见" in body:
            head, tail = body.split("### 参见", 1)
            rel_paths = set(re.findall(r"\]\((\.\./\.\./units/[^)]+)\)", head))
            kept = []
            for line in tail.split("\n"):
                m = re.search(r"\]\((\.\./\.\./units/[^)]+)\)", line)
                if m and m.group(1) in rel_paths:
                    n_see += 1
                    continue
                kept.append(line)
            new_tail = "\n".join(kept).strip()
            body = head.rstrip() + ("\n\n### 参见\n\n" + new_tail + "\n" if new_tail.strip("- \n") else "")
            body = re.sub(r"\n{3,}", "\n\n", body)

        f.write_text(dump_card(fm, body), encoding="utf-8")

    # 证据引文按句截断
    for f in sorted(EVID.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        lines = f.read_text(encoding="utf-8").split("\n")
        out = []
        for line in lines:
            if line.startswith("| evd-"):
                cells = [c.strip() for c in line.strip("|").split("|")]
                if len(cells) == 9:
                    q = cells[5]
                    q2 = re_truncate(q.replace("……", ""))
                    if q2 != q:
                        n_evd += 1
                    cells[5] = q2
                    line = "| " + " | ".join(cells) + " |"
            out.append(line)
        f.write_text("\n".join(out), encoding="utf-8")

    print(f"子类改名 {n_sub} 张；关系标签 {n_rel} 行；参见去重 {n_see} 条；证据引文重截 {n_evd} 条")
    return 0


if __name__ == "__main__":
    sys.exit(main())
