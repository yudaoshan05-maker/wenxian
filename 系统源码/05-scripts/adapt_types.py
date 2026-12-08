#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""类型与字段适配审查（手册 §4 分类、§5 字段、§8.5 工作流调整）。

它做两件事，界线分明：

1. **检查**（默认）：台账与卡片的 type / sub_type 是否落在受控表内，
   台账与所挂卡是否同型，卡内字段键落在「核心 / 扩展 / 一次性」哪一档，
   同类型内是否同一属性用了两个键，是否违反手册 5.5「四类移出内容」，
   是否有占位词。

2. **归一**（--apply）：只做机器能负责的事，全部可复算、可回退：
   - 台账 sub_type 按 `01-rules/01-sub-types.md` 的迁移表归一（映射表从 md 读，不写死）；
   - 台账 type/sub_type 为空且挂了卡 → 从卡回填（条目就是该卡的准入记录，同型不是推断）；
   - 同类型内同一属性两个键 → 统一到受控名（date→year、maker→creator 等），
     并同步证据表的 `field` 列。**只在目标键不存在时改**，同时存在即停手报冲突。

它**不做**的事：不猜类型、不合并语义不同的近义字段（如 provenance 出土地 vs collection 馆藏）、
不把内容搬到别节。凡需要判断的，只出报告，交给人。

用法：
    python 05-scripts/adapt_types.py --check
    python 05-scripts/adapt_types.py --check --workdir 2026-12-07-早期文明
    python 05-scripts/adapt_types.py --apply
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "01-rules"
UNITS = ROOT / "03-knowledge" / "units"
EVID = ROOT / "03-knowledge" / "evidence"
CATALOG = ROOT / "04-processing" / "catalog"

# 手册 5.5 / `02-fields.md` §三：这四类属性属于别的层，不进内容。
# 只登记**明确写了去处**的，没写去处的（如 publisher 属出版物书目身份）不在此列。
LAYER_VIOLATIONS = {
    "name_original": ("aliases", "手册 5.5：姓名形式→元数据 aliases"),
    "name_zh": ("aliases", "手册 5.5：姓名形式→元数据 aliases"),
    "title_original": ("aliases", "手册 5.5：题名原文→元数据 aliases（工作/出版物通用）"),
    "translation_status": ("aliases", "02-fields §二：译名状态并入 aliases 注记"),
    "translation_note": ("aliases", "02-fields §二：译名状态并入 aliases 注记"),
    "source_conflict": ("## 评价与争议", "手册 5.3：异文与依据属评价与争议节"),
    "historiographic_note": ("## 评价与争议", "手册 5.3：来源判断属评价与争议节"),
    "scope_note": ("## 来源语境", "手册 5.3：范围限制属来源语境节"),
}

# 节级字段：某些类型把它列进了核心字段（term.scope_note），那里不算违规。
SECTION_FIELDS_EXEMPT = {"term": {"scope_note"}}

# 同类型内同一属性的两个键 → 统一到受控名。判据：语义同一（都指创作时间/制作者/步骤/产物），
# 且受控名在 `type-rules.yml` 的 fields 里。**语义不同的不合并**：
# provenance（出土地）≠ collection（馆藏），两块在同一张卡里并列存在，合并会造出一条假事实。
FIELD_SYNONYMS = {
    "work": {"date": "year", "maker": "creator", "maker / inventor": "creator"},
    "procedure": {
        "procedure_name": "action_name",
        "steps": "process_steps",
        "products": "outputs",
        "materials": "materials_used",
    },
}

FIELD_RE = re.compile(r"\*\*([A-Za-z_][A-Za-z0-9_ /|]*)\*\*")
FIELD_VALUES = re.compile(r"\*\*([A-Za-z_][A-Za-z0-9_ /|]*)\*\*\s*[:：]\s*([^\n]*)")
EVD_ROW = re.compile(r"^\|\s*(evd-[^|]+?)\s*\|")


# ---------------------------------------------------------------- 读
def load_rules():
    return yaml.safe_load((RULES / "type-rules.yml").read_text(encoding="utf-8"))


def parse_migration():
    """从 01-sub-types.md 的迁移表读「废除值 → 去向」。不写死，避免与规则书脱钩。

    表里有三种去向：
      `→ \\`x.y\\``      换成同类另一个子类
      `→ \\`y\\` 类`     换成**另一个类型**（子类随之清空）——这一种最容易被误读成子类别名
      `→ **留空**`      清空
      `→ A 或 B`        两可，机器不替人选

    一格列多个值时按位置配对（`metal_casting / glassblowing / ceramic_forming`
    → `metalworking / glassmaking / ceramic`），前缀取左端第一个值所属的类型。
    """
    text = (RULES / "01-sub-types.md").read_text(encoding="utf-8")
    mapping, ambiguous, blank = {}, {}, []
    for line in text.split("\n"):
        if not line.startswith("|") or "`" not in line:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        left = cells[0]
        if not left.startswith("`"):
            continue
        if "等" in left:  # 「procedure.glassblowing 等 6 个」——无逐项清单，只能跳过
            ambiguous[left] = cells[2]
            continue
        dest = cells[2]
        if "或" in dest:
            ambiguous[left] = dest
            continue
        lefts = re.findall(r"`([a-z_.]+)`", left)
        rights = re.findall(r"`([a-z_.]+)`", dest)
        if not lefts:
            continue
        prefix = lefts[0].split(".")[0] if "." in lefts[0] else None
        if "留空" in dest:
            blank.extend(v if "." in v else f"{prefix}.{v}" for v in lefts)
            continue
        if len(lefts) == len(rights) and len(lefts) > 1:
            for l, r in zip(lefts, rights):
                key = l if "." in l else f"{prefix}.{l}"
                mapping[key] = r if "." in r else f"{prefix}.{r}"
        elif len(rights) == 1:
            r = rights[0]
            key = lefts[0] if "." in lefts[0] else (f"{prefix}.{lefts[0]}" if prefix else lefts[0])
            # 去向不带点 = 换成另一个类型，子类清空
            mapping[key] = r if "." in r else f"{r}.__type__"
    return mapping, blank, ambiguous


def split_front(text):
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", text, re.S)
    if not m:
        return None, text
    return yaml.safe_load(m.group(1)) or {}, m.group(2)


def body_section(body, name):
    if f"## {name}" not in body:
        return ""
    return body.split(f"## {name}", 1)[1].split("\n## ", 1)[0]


def load_cards():
    out = {}
    for f in sorted(UNITS.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        meta, body = split_front(f.read_text(encoding="utf-8"))
        if not meta:
            continue
        keys = [m.group(1).strip() for m in FIELD_RE.finditer(body_section(body, "知识主体"))]
        out[f.stem] = {
            "path": f,
            "dir": f.parent.name,
            "meta": meta,
            "fields": keys,
            "body": body,
        }
    return out


def load_triages(workdir=None):
    out = {}
    for p in sorted(CATALOG.glob("*/triage.yml")):
        if p.parent.name.startswith("_"):
            continue
        if workdir and p.parent.name != workdir:
            continue
        out[p.parent.name] = (p, yaml.safe_load(p.read_text(encoding="utf-8")) or {})
    return out


# ---------------------------------------------------------------- 检查
def check_types(rules, cards, triages, mig, blank, ambiguous):
    types = {t["id"]: t for t in rules["types"]}
    sub = {tid: {s["id"] for s in (t.get("sub_types") or [])} for tid, t in types.items()}
    rep = defaultdict(list)

    for slug, c in cards.items():
        t = c["meta"].get("type")
        s = (c["meta"].get("sub_type") or "").strip()
        if t not in types:
            rep["card_type_illegal"].append(f"{slug}: type={t!r}")
            continue
        if s and s not in sub[t]:
            rep["card_subtype_illegal"].append(f"{slug}: {t}.{s}")

    for batch, (path, doc) in triages.items():
        for it in doc.get("items") or []:
            t = (it.get("type") or "").strip()
            s = (it.get("sub_type") or "").strip()
            where = f"{batch} {it['id']}「{it['surface']}」"
            if not t:
                (rep["triage_type_empty_has_card"] if it.get("card") and it["card"] in cards
                 else rep["triage_type_empty"]).append(where)
                continue
            if t not in types:
                rep["triage_type_illegal"].append(f"{where}: type={t!r}")
                continue
            if s and s not in sub[t]:
                if f"{t}.{s}" in mig or f"{t}.{s}" in blank:
                    rep["triage_subtype_stale"].append(f"{where}: {t}.{s}")
                else:
                    rep["triage_subtype_illegal"].append(f"{where}: {t}.{s}")
            card = it.get("card") or ""
            if card and card in cards and it.get("status") not in ("merge", "reject"):
                # merge 条目的 card 指向「内容并进了哪张卡」，不是同型身份，比类型会误报。
                ct = cards[card]["meta"].get("type")
                cs = (cards[card]["meta"].get("sub_type") or "").strip()
                if t != ct:
                    rep["triage_card_type_mismatch"].append(f"{where}: 台账 {t} ≠ 卡 {ct}")
                elif s != cs:
                    rep["triage_card_subtype_mismatch"].append(f"{where}: 台账 {s!r} ≠ 卡 {cs!r}")
            mi = (it.get("merged_into") or "").strip()
            if it.get("status") == "merge":
                if not mi:
                    rep["merge_target_missing"].append(where)
                elif mi == it["surface"]:
                    rep["merge_target_self"].append(f"{where}: merged_into 指向自身")
                elif mi not in cards and mi not in {x["surface"] for x in doc.get("items") or []}:
                    rep["merge_target_unknown"].append(f"{where}: merged_into={mi!r} 既非卡也非台账条目")
    return rep, sub, types


def check_fields(rules, cards):
    types = {t["id"]: t for t in rules["types"]}
    generic = set(rules.get("generic_fields") or [])
    rep = defaultdict(list)
    usage = defaultdict(lambda: defaultdict(list))  # type -> key -> [slug]

    for slug, c in cards.items():
        t = c["meta"].get("type")
        core = set((types.get(t) or {}).get("fields") or []) | generic
        for k in c["fields"]:
            usage[t][k].append(slug)
        ext = [k for k in c["fields"] if k not in core]
        if ext:
            rep["field_extended"].append(f"{slug}({t}): {', '.join(ext)}")

        for k in c["fields"]:
            if k in SECTION_FIELDS_EXEMPT.get(t, set()):
                continue
            if k in LAYER_VIOLATIONS:
                dest, why = LAYER_VIOLATIONS[k]
                rep["field_layer_violation"].append(f"{slug}({t}): {k} → {dest}（{why}）")

        body_kb = body_section(c["body"], "知识主体")
        for k, val in FIELD_VALUES.findall(body_kb):
            head = val.strip()[:12]
            if any(head.startswith(w) for w in ("待补", "待填", "TBD", "TODO", "None", "不详", "N/A")):
                rep["field_placeholder"].append(f"{slug}: 「{k}」整段值为占位词「{head}」")
        if "（待补）" in body_kb or "(待补)" in body_kb:
            rep["field_pending_mark"].append(
                f"{slug}: 知识主体出现「（待补）」——手册 5.4 第 3 条不写待补，未知写「未载」")

        syn = FIELD_SYNONYMS.get(t) or {}
        clash = sorted({syn[k] for k in c["fields"] if k in syn} & set(c["fields"]))
        if clash:
            rep["field_synonym_conflict"].append(f"{slug}({t}): 同卡同时用 {clash}")

        secs = re.findall(r"^## (.+)$", c["body"], re.M)
        order = [s for s in ("描述", "知识主体", "来源语境", "评价与争议", "关系") if s in secs]
        missing = [s for s in ("描述", "知识主体", "关系") if s not in secs]
        if missing:
            rep["section_missing"].append(f"{slug}: 缺 {missing}")

    # 一次性键：同类只出现一次的扩展键——不是错，是「字段跟着材料走」的常态，
    # 但按 8.5 应进字段候选池，不进受控表。
    one_off = {t: [k for k, v in d.items() if len(v) == 1]
               for t, d in usage.items()}
    return rep, usage, one_off


def check_evidence_fields(cards):
    """证据表的 field 列取的是卡内的锚点名：内容字段、节名、或元数据键。

    只看「卡里根本没有这个名字」——这是硬错（status.py 会把它算成字段无证据，
    同时把真正的字段报成缺口）。引文是否真的支持该字段，是语义判断，不在此处。
    """
    bad, dup = [], []
    for f in sorted(EVID.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        lines = f.read_text(encoding="utf-8").split("\n")
        hdr = next((i for i, l in enumerate(lines) if l.startswith("| evidence_id")), None)
        if hdr is None:
            continue
        cols = [c.strip() for c in lines[hdr].strip().strip("|").split("|")]
        if "field" not in cols or "ku_id" not in cols:
            continue
        fi, ki = cols.index("field"), cols.index("ku_id")
        qi = cols.index("original_quote") if "original_quote" in cols else None
        quotes, nrow = [], 0
        for l in lines[hdr + 2:]:
            if not l.startswith("| evd-"):
                continue
            cells = [c.strip() for c in l.strip().strip("|").split("|")]
            if len(cells) <= max(fi, ki):
                continue
            nrow += 1
            if qi is not None and len(cells) > qi:
                quotes.append(cells[qi])
            ku = cells[ki].split("/")[-1]
            if ku not in cards:
                continue
            c = cards[ku]
            anchors = set(re.findall(r"\*\*([A-Za-z_][A-Za-z0-9_ /|]*)\*\*", c["body"]))
            anchors |= set(re.findall(r"^## (.+)$", c["body"], re.M))
            anchors |= set(c["meta"].keys())
            anchors |= {"描述", "知识主体", "来源语境", "评价与争议", "关系", "English"}
            if cells[fi] not in anchors:
                bad.append((f, cells[fi], ku))
        if quotes:
            from collections import Counter
            cq = Counter(quotes)
            d = sum(v - 1 for v in cq.values() if v > 1)
            if d:
                dup.append((f, nrow, d, len(cq)))
    return bad, dup


# ---------------------------------------------------------------- 归一
def apply_all(rules, cards, triages, mig, blank, log):
    types = {t["id"]: t for t in rules["types"]}
    sub = {tid: {s["id"] for s in (t.get("sub_types") or [])} for tid, t in types.items()}

    # 1. 台账子类迁移
    for batch, (path, doc) in triages.items():
        changed = 0
        for it in doc.get("items") or []:
            t = (it.get("type") or "").strip()
            s = (it.get("sub_type") or "").strip()
            if not t or not s or t not in types:
                continue
            if f"{t}.{s}" in blank:
                it["sub_type"] = ""
                log.append(f"{batch} {it['id']}: sub_type {t}.{s} → 留空（迁移表）")
                changed += 1
                continue
            dest = mig.get(f"{t}.{s}")
            if not dest:
                continue
            if dest.endswith(".__type__"):
                new_t = dest.split(".", 1)[0]
                if new_t not in types:
                    log.append(f"跳过 {batch} {it['id']}: 迁移目标类型 {new_t} 不存在")
                    continue
                it["type"] = new_t
                it["sub_type"] = ""
                log.append(f"{batch} {it['id']}: type {t} → {new_t}（迁移表：换类，子类清空）")
                changed += 1
                continue
            dt, ds = dest.split(".", 1)
            if dt != t or ds not in sub[t]:
                log.append(f"跳过 {batch} {it['id']}: 迁移目标 {dest} 不属于 {t}")
                continue
            it["sub_type"] = ds
            log.append(f"{batch} {it['id']}: sub_type {t}.{s} → {dest}（迁移表）")
            changed += 1
        if changed:
            path.write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=200),
                            encoding="utf-8")

    # 2. 台账空 type 且有卡 → 从卡回填
    for batch, (path, doc) in triages.items():
        changed = 0
        for it in doc.get("items") or []:
            if (it.get("type") or "").strip():
                continue
            card = it.get("card") or ""
            if not card or card not in cards:
                continue
            c = cards[card]["meta"]
            it["type"] = c.get("type") or ""
            it["sub_type"] = (c.get("sub_type") or "")
            log.append(f"{batch} {it['id']}「{it['surface']}」: type 空 → {it['type']}"
                       f"（从所挂卡 {card} 回填）")
            changed += 1
        if changed:
            path.write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=200),
                            encoding="utf-8")

    # 2b. merge 条目 merged_into 指向自身 → 改指同卡的非 merge 条目（唯一才改）
    for batch, (path, doc) in triages.items():
        items = doc.get("items") or []
        changed = 0
        for it in items:
            if it.get("status") != "merge" or (it.get("merged_into") or "").strip() != it["surface"]:
                continue
            cand = [x for x in items if x.get("card") and x.get("card") == it.get("card")
                    and x.get("status") != "merge"]
            if len(cand) != 1:
                log.append(f"跳过 {batch} {it['id']}: 同卡条目 {len(cand)} 个，去处不唯一")
                continue
            it["merged_into"] = cand[0]["surface"]
            log.append(f"{batch} {it['id']}「{it['surface']}」: merged_into 自身 → {cand[0]['surface']}"
                       f"（同卡 {it['card']} 的唯一非合并条目）")
            changed += 1
        if changed:
            path.write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=200),
                            encoding="utf-8")

    # 3. 同义键统一（卡 + 证据 field 同步）
    for slug, c in cards.items():
        t = c["meta"].get("type")
        syn = FIELD_SYNONYMS.get(t) or {}
        if not syn:
            continue
        text = c["path"].read_text(encoding="utf-8")
        touched = {}
        for old, new in syn.items():
            if old not in c["fields"]:
                continue
            if new in c["fields"]:
                log.append(f"跳过 {slug}: {old} 与 {new} 同卡并存，语义需人判")
                continue
            # 只换正文里那一处粗体键，不碰别节；兼容 `**steps**（说明）:` 这种写法。
            parts = text.split("## 知识主体", 1)
            if len(parts) != 2:
                continue
            head, tail = parts
            rest = tail.split("\n## ", 1)
            kb = rest[0].replace(f"**{old}**", f"**{new}**")
            text = head + "## 知识主体" + kb + ("\n## " + rest[1] if len(rest) > 1 else "")
            touched[old] = new
            log.append(f"{slug}: 字段 {old} → {new}（同类型同一属性统一到受控名）")
        if touched:
            c["path"].write_text(text, encoding="utf-8")
            evp = EVID / c["dir"] / f"{slug}.md"
            if evp.exists():
                lines = evp.read_text(encoding="utf-8").split("\n")
                n = 0
                for i, l in enumerate(lines):
                    if not l.startswith("| evd-"):
                        continue
                    for old, new in touched.items():
                        l = re.sub(r"\| " + re.escape(old) + r" \|", f"| {new} |", l, count=1)
                    if l != lines[i]:
                        lines[i] = l
                        n += 1
                # 证据行可能只写了旧键的前半截（plow 用 maker，卡里写的是 maker / inventor），
                # 所以按「旧键及其首段」一并认。
                for i, l in enumerate(lines):
                    if not l.startswith("| evd-"):
                        continue
                    for old_k, new_k in syn.items():
                        head = old_k.split(" / ")[0]
                        for cand in (old_k, head):
                            if re.search(r"\| " + re.escape(cand) + r" \|", l):
                                l = re.sub(r"\| " + re.escape(cand) + r" \|", f"| {new_k} |", l, count=1)
                                n += 1
                                break
                    lines[i] = l
                evp.write_text("\n".join(lines), encoding="utf-8")
                log.append(f"{slug}: 证据表 field 列同步 {n} 行")
    normalize_evidence_fields(cards, log)
    return log



def normalize_evidence_fields(cards, log):
    """证据行的 field 落在卡里找不到时，看它是不是某个已统一字段的旧名，是就改。

    只管「旧名 → 受控名」这一种，且受控名必须已在卡里存在；其余一律不动。
    """
    for f in sorted(EVID.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        lines = f.read_text(encoding="utf-8").split("\n")
        hdr = next((i for i, l in enumerate(lines) if l.startswith("| evidence_id")), None)
        if hdr is None:
            continue
        cols = [c.strip() for c in lines[hdr].strip().strip("|").split("|")]
        if "field" not in cols or "ku_id" not in cols:
            continue
        fi, ki = cols.index("field"), cols.index("ku_id")
        n = 0
        for i, l in enumerate(lines[hdr + 2:], start=hdr + 2):
            if not l.startswith("| evd-"):
                continue
            cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            if len(cells) <= max(fi, ki):
                continue
            ku = cells[ki].split("/")[-1]
            if ku not in cards:
                continue
            anchors = set(re.findall(r"\*\*([A-Za-z_][A-Za-z0-9_ /|]*)\*\*", cards[ku]["body"]))
            anchors |= set(cards[ku]["meta"].keys())
            if cells[fi] in anchors:
                continue
            syn = FIELD_SYNONYMS.get(cards[ku]["meta"].get("type")) or {}
            for old_k, new_k in syn.items():
                if cells[fi] in (old_k, old_k.split(" / ")[0]) and new_k in anchors:
                    lines[i] = re.sub(r"\| " + re.escape(cells[fi]) + r" \|", f"| {new_k} |", lines[i], count=1)
                    log.append(f"{f.name}: 证据字段 {cells[fi]} → {new_k}（卡内受控名）")
                    n += 1
                    break
        if n:
            f.write_text("\n".join(lines), encoding="utf-8")
    return log


# ---------------------------------------------------------------- 报告
def render(rep, usage, one_off, mig, blank, ambiguous, ev_bad, ev_dup, cards, triages):
    types_n = Counter(c["meta"].get("type") for c in cards.values())
    L = ["# 类型与字段适配审查", ""]
    L.append(f"- 卡片 {len(cards)} 张（{len(set(c['meta'].get('type') for c in cards.values()))} 类）")
    L.append(f"- 台账 {len(triages)} 批 / {sum(len(d.get('items') or []) for _, d in triages.values())} 条")
    L.append(f"- 迁移表 {len(mig)} 条可用 + {len(blank)} 条留空 + {len(ambiguous)} 条两可（机器不选）")
    L.append("")
    L.append("> 本审查只判「在不在受控表内」「同不同型」「键在不在这类字段组里」，"
             "不判「这个对象该是什么类型」。后者是语义裁定，见各批 `boundary-audit.md`。")
    L.append("")

    def block(title, key, note):
        rows = rep.get(key) or []
        L.extend([f"## {title}（{len(rows)}）", "", note, ""])
        L.extend(f"- {r}" for r in rows) if rows else L.append("- 无。")
        L.append("")

    block("T1 卡 type 非法", "card_type_illegal", "不在 15 类内，卡无法解析字段组。")
    block("T2 卡 sub_type 非法", "card_subtype_illegal", "不在该类受控子类内（手册 4.3：未列出的一律非法）。")
    block("T3 台账 type 非法", "triage_type_illegal", "台账是准入记录，类型非法则该记录不可引用。")
    block("T4 台账 sub_type 为废除值（可迁移）", "triage_subtype_stale",
          "`01-sub-types.md` 迁移表里有明确去向——这是 1.3.1 只迁了卡、没迁台账的残留。")
    block("T5 台账 sub_type 非法且无去向", "triage_subtype_illegal", "迁移表也没给去向，需人判或留空。")
    block("T6 台账 type 为空但有卡", "triage_type_empty_has_card",
          "条目就是该卡的准入记录，类型可从卡机械回填，不是推断。")
    block("T7 台账 type 为空且无卡", "triage_type_empty", "无卡可回填，只能人判。")
    block("T8 台账与所挂卡不同型", "triage_card_type_mismatch", "一条记录挂到别的类的卡上，账实不符。")
    block("T9 台账与所挂卡同型但子类不同", "triage_card_subtype_mismatch",
          "子类决定字段模板，两边不一致会让字段审查对不上。")
    block("T10 merge 条目未指向任何去处", "merge_target_missing", "合并了但没写并入哪里，下次会重提。")
    block("T11 merge 条目的 merged_into 指向自身", "merge_target_self", "等于没写去处，且能过表单校验。")
    block("T12 merge 条目的 merged_into 无法解析", "merge_target_unknown", "既非卡也非台账条目，链接断了。")

    L.extend(["## F1 卡内字段超出该类核心字段组（按类汇总）", "",
              "核心字段组来自 `type-rules.yml` 的 `fields`，是**下限**不是上限：",
              "手册 5.4 第 1 条「字段跟着知识走」。超出的键按出现次数分三档——",
              "≥5 次：扩展字段，应登记；2–4 次：观察；1 次：一次性，按 8.5 进候选池。", ""])
    for t, d in sorted(usage.items(), key=lambda kv: -sum(len(v) for v in kv[1].values())):
        core = set()
        ext = [(k, len(v)) for k, v in d.items()]
        L.append(f"### {t}（{len(types_n)} 张卡中 {types_n.get(t, 0)} 张）")
        L.append("")
        L.append("| 字段键 | 出现 | 档 |")
        L.append("|---|---:|---|")
        for k, n in sorted(ext, key=lambda x: (-x[1], x[0])):
            L.append(f"| `{k}` | {n} | {'一次性' if n == 1 else ('扩展' if n >= 5 else '观察')} |")
        L.append("")

    block("F2 违反手册 5.5「四类移出内容」", "field_layer_violation",
          "这些键属别的层（元数据 aliases／来源语境／评价与争议），留在知识主体即一条信息两个位置。")
    block("F3 同卡同时使用同义两键", "field_synonym_conflict", "一字段一属性被拆成两行，读数会重复。")
    block("F4 占位词（整段值）", "field_placeholder", "手册 5.4 第 3 条：无内容整段不出现，不写「待补」「None」。")
    block("F5 「（待补）」括注", "field_pending_mark", "「未载」是来源沉默，「（待补）」是按我们的计划留空——前者可写，后者不可。")
    block("F6 五节缺必备节", "section_missing", "手册 5.3：描述／知识主体／关系不可省。")

    L.extend(["## F7 证据表 field 列在卡里找不到锚点", "",
              "`status.py` 用「卡内字段 − 证据 field − 来源沉默」算缺口；名字对不上，",
              "就会把有证据的字段报成无证据，同时把不存在的字段算成已证。", ""])
    if ev_bad:
        for f, fld, ku in ev_bad:
            L.append(f"- `{f.name}`：field `{fld}` 在卡 `{ku}` 里没有对应锚点")
    else:
        L.append("- 无。")
    L.append("")

    L.extend(["## F8 同一张证据表内引文复用", "",
              "不是错，但决定「一行一陈述」能否成立：一句话被 N 个字段共用，",
              "说明这一行是照**行**填的，不是照**陈述**填的。复用率高的表，判读时必被拆。", "",
              "| 证据表 | 行数 | 复用行 | 不同引文 |", "|---|---:|---:|---:|"])
    for f, n, d, u in sorted(ev_dup, key=lambda x: -x[2]):
        L.append(f"| `{f.name}` | {n} | {d} | {u} |")
    L.append("")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description="类型与字段适配审查")
    ap.add_argument("--check", action="store_true", help="只审查（默认）")
    ap.add_argument("--apply", action="store_true", help="应用可证实的归一")
    ap.add_argument("--workdir", default=None, help="只看某一批台账")
    ap.add_argument("--json", default=None, help="把结果写成 JSON")
    args = ap.parse_args(argv)

    rules = load_rules()
    mig, blank, ambiguous = parse_migration()
    cards = load_cards()
    triages = load_triages(args.workdir)

    rep, sub, types = check_types(rules, cards, triages, mig, blank, ambiguous)
    frep, usage, one_off = check_fields(rules, cards)

    log = []
    if args.apply:
        log = apply_all(rules, cards, triages, mig, blank, [])
        cards = load_cards()
        triages = load_triages(args.workdir)
        rep, sub, types = check_types(rules, cards, triages, mig, blank, ambiguous)
        frep, usage, one_off = check_fields(rules, cards)

    ev_bad, ev_dup = check_evidence_fields(cards)

    print("类型与字段适配审查")
    for k in sorted(rep):
        print(f"  {k:34} {len(rep[k])}")
    for k in sorted(frep):
        n = len(frep[k])
        print(f"  {k:34} {n}")
    print(f"  {'evidence_field_mismatch':34} {len(ev_bad)}")
    print(f"  {'evidence_quote_duplicate':34} {sum(d for _, _, d, _ in ev_dup)}")

    if args.apply:
        print(f"\n归一动作 {len(log)} 条：")
        for l in log:
            print("  - " + l)

    md = render(rep, usage, one_off, mig, blank, ambiguous, ev_bad, ev_dup, cards, triages)
    out = ROOT / "04-processing" / "reports" / "_type-field-audit.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md, encoding="utf-8")
    print(f"\n报告：{out.relative_to(ROOT)}")

    if args.json:
        payload = {
            "checks": {k: v for k, v in rep.items()},
            "field_checks": {k: v for k, v in frep.items()},
            "usage": {t: {k: len(v) for k, v in d.items()} for t, d in usage.items()},
            "one_off": one_off,
            "evidence_field_mismatch": [f"{f.name}:{k}:{ku}" for f, k, ku in ev_bad],
            "evidence_quote_duplicate": [{"file": f.name, "rows": n, "dup": d, "distinct": u} for f, n, d, u in ev_dup],
            "applied": log,
        }
        Path(args.json).write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"JSON：{args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
