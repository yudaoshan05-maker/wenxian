#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""卡片格式校验（手册 3.1 / 5.2 / 6.1 / 7.1 / 十）。

只做机械校验：不判类型、不判关系方向、不判知识结构。
    python 05-scripts/validate.py            # 全库
    python 05-scripts/validate.py --only persons
退出码：0 = 无 E 级错误；1 = 有 E 级错误。
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "03-knowledge" / "units"
EVID = ROOT / "03-knowledge" / "evidence"
RULES = ROOT / "01-rules"

CODES = {
 "E001": "frontmatter 无法解析",
 "E002": "缺必需元数据字段（title/name_en/type/sources/created/updated）",
 "E003": "type 不在 15 类枚举内",
 "E005": "元数据超出 14 项（手册 5.2 硬规则：不得新增字段）",
 "E006": "枚举字段取值非法（status 等）",
 "E007": "正文缺五节中的必备节（描述/知识主体/关系）",
 "E008": "slug 重复",
 "E009": "关系目标文件不存在（悬空边）",
 "E010": "关系行格式非法（须「中文（pred_id）：[标题](路径)」）",
 "E011": "sources 条目缺 citation/location/doc_id",
 "E012": "updated 不是 {date, note} 列表",
 "E018": "sub_type 不在受控子类表内；或 01-sub-types.md 与 type-rules.yml 不一致",
 "E019": "type 与所在目录不一致",
 "E020": "sources[].doc_id 与 registry.yml 不一致或未登记",
 "E021": "证据表不是 9 列",
 "E022": "evidence_id 重复",
 "E023": "evidence_id 格式非法（应为 evd-<slug>-NNN）",
 "E024": "证据行 ku_id 无对应卡片",
 "E025": "source_span 格式非法（应为 chNN L12 或 chNN L12–L15）",
 "E026": "original_quote 为空（原书来源必填逐字）",
 "E028": "claim_scope 不在五级内",
 "E029": "independence_group 与 registry.yml 登记不一致",
 "E030": "谓词不在 44 条受控表（含反向）内",
 "E031": "关系的 domain/range 与谓词表不符",
 "E032": "type=civilization 但缺国家阶段/最大单位/复合性要件",
 "E033": "sources[].citation 与 doc_id 指向的来源零重合（来源错配）",
 "E034": "台账 triage.yml 的 type/sub_type 越界（非空时须在 15 类与受控子类内）",
 "W001": "卡片有可引来源但没有证据表，或证据表 0 行",
 "W002": "描述节缺 English（手册 5.3 要求中英双语）",
 "W003": "正文「参见」与「关系」指向同一目标（一条信息在两个位置）",
 "W004": "正文过短（字符数不足，疑似元数据壳）",
 "W005": "缺 status（须 active/superseded）",
 "W006": "书目级卡（来源均 bibliographic_only）：无正文可引，证据表为空属预期",
}

ALLOWED_META = {
 "title", "name_en", "type", "sources", "created", "updated", "aliases",
 "sub_type", "status", "conflicts", "evidence_status", "confidence",
 "links", "location",
}
SCOPES = {"entity_identity_only", "basic_fact", "bibliographic_fact",
          "source_claim", "interpretive_claim"}


def parse_subtypes_md():
    """人读表：## 15 类受控子类 的表格。规则书自称"与 type-rules.yml 必须一致"，
    所以这里真的去比对，而不是只比对卡片。"""
    txt = (RULES / "01-sub-types.md").read_text(encoding="utf-8")
    sec = txt.split("## 15 类受控子类", 1)[1].split("## 已废除", 1)[0]
    out = {}
    for line in sec.split("\n"):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 2 or cells[0] in ("类型",) or set(cells[0]) <= {"-", " "}:
            continue
        ids = [m.group(1) for m in (re.match(r"([a-z_]+)", p.strip())
                                    for p in cells[1].split("／")) if m]
        if ids:
            out[cells[0]] = ids
    return out


def overlap(text, title, creator):
    """citation 与该来源的特征词是否有 ≥4 字重合。用于抓"doc_id 指错书"。"""
    norm = lambda s: re.sub(r"[^\w\u4e00-\u9fa5]", "", s or "")
    c, t = norm(text), norm(title)
    if len(t) >= 4 and any(t[i:i + 4] in c for i in range(len(t) - 3)):
        return True
    tl = (creator or "").lower()
    if len(tl) >= 3 and tl in (text or "").lower():
        return True
    return False


def load():
    domain = yaml.safe_load((RULES / "domain.yml").read_text(encoding="utf-8"))
    rules = yaml.safe_load((RULES / "type-rules.yml").read_text(encoding="utf-8"))
    preds = yaml.safe_load((RULES / "predicates.yml").read_text(encoding="utf-8"))
    reg = yaml.safe_load((ROOT / "02-sources" / "registry.yml").read_text(encoding="utf-8"))
    typ = domain["enums"]["type"]
    dirs = domain["type_dirs"]
    subs = {t["id"]: {s["id"] for s in (t.get("sub_types") or [])} for t in rules["types"]}
    legal, dom_range = {}, {}
    for g in preds["groups"]:
        for t in g["types"]:
            legal[t["id"]] = t
            legal[t["inverse"]] = t
            dom_range[t["id"]] = (t["domain"], t["range"])
            dom_range[t["inverse"]] = (t["range"], t["domain"])
    groups = {k: v.get("independence_group") for k, v in reg["sources"].items()}
    regs = reg["sources"]
    required = domain.get("required_fields") or ["title", "name_en", "type", "sources", "created", "updated"]
    optional = domain.get("optional_fields") or []
    subs_md = parse_subtypes_md()
    return typ, dirs, subs, legal, dom_range, groups, regs, required, optional, subs_md


def split(t):
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", t, re.S)
    if not m:
        return None, None
    try:
        return yaml.safe_load(m.group(1)) or {}, m.group(2)
    except Exception:
        return None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only")
    a = ap.parse_args()
    typ, dirs, subs, legal, dom_range, groups, regs, required, optional, subs_md = load()
    rep = {k: [] for k in CODES}
    # 规则书自称"人读表与机器事实源必须一致" → 这里真的比对，不一致报 E018。
    for t, ids in subs_md.items():
        yml = subs.get(t)
        if yml is None:
            rep["E018"].append(f"01-sub-types.md 有 {t}，type-rules.yml 无此类")
            continue
        if set(ids) != yml:
            only_md = sorted(set(ids) - yml)
            only_yml = sorted(yml - set(ids))
            rep["E018"].append(f"{t}: 仅 md {only_md} / 仅 yml {only_yml}")
    for t in subs:
        if t not in subs_md:
            rep["E018"].append(f"type-rules.yml 有 {t}，01-sub-types.md 无此类")
    allowed = set(required) | set(optional)
    cards = {}
    for f in sorted(UNITS.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        if a.only and f.parent.name != a.only:
            continue
        rel = f.relative_to(ROOT)
        fm, body = split(f.read_text(encoding="utf-8"))
        if fm is None:
            rep["E001"].append(str(rel)); continue
        if f.stem in cards:
            rep["E008"].append(f"{rel} 与 {cards[f.stem]}")
        cards[f.stem] = str(rel)

        for k in required:
            if not fm.get(k):
                rep["E002"].append(f"{rel} 缺 {k}")
        t = fm.get("type")
        if t not in typ:
            rep["E003"].append(f"{rel} type={t}")
            continue
        if dirs.get(t) != f.parent.name:
            rep["E019"].append(f"{rel} type={t} 应在 {dirs.get(t)}/")
        extra = set(fm) - allowed
        if extra:
            rep["E005"].append(f"{rel} 多出 {sorted(extra)}")
        if fm.get("sub_type") and fm["sub_type"] not in subs.get(t, set()):
            rep["E018"].append(f"{rel} {t}.{fm['sub_type']}")
        if not fm.get("status"):
            rep["W005"].append(str(rel))
        elif fm["status"] not in {"active", "superseded"}:
            rep["E006"].append(f"{rel} status={fm['status']}")
        upd = fm.get("updated")
        if not isinstance(upd, list) or any(not isinstance(u, dict) or "date" not in u for u in upd):
            rep["E012"].append(str(rel))
        biblio_only = bool(fm.get("sources"))
        for s in fm.get("sources") or []:
            if not all(s.get(k) for k in ("citation", "location", "doc_id")):
                rep["E011"].append(f"{rel} sources 缺键")
            did = s.get("doc_id")
            if did not in groups:
                rep["E020"].append(f"{rel} doc_id={did} 未在 registry 登记")
                biblio_only = False
                continue
            meta = regs.get(did) or {}
            if meta.get("status") != "bibliographic_only":
                biblio_only = False
            if not overlap(f"{s.get('citation')} {s.get('location')}",
                           meta.get("title", ""), meta.get("creator", "")):
                rep["E033"].append(f"{rel} doc_id={did}，citation 无该来源特征词：{str(s.get('citation'))[:36]}")

        for h in ("描述", "知识主体", "关系"):
            if not re.search(rf"(?m)^##\s+{h}\s*$", body):
                rep["E007"].append(f"{rel} 缺 ## {h}")
        if re.search(r"(?m)^##\s+描述\s*$", body) and "**English:**" not in body:
            rep["W002"].append(str(rel))
        if len(re.sub(r"\s", "", body)) < 200:
            rep["W004"].append(str(rel))
        if t == "civilization":
            miss = [k for k in ("state_form", "period") if k not in body]
            if len(miss) >= 2:
                rep["E032"].append(f"{rel} 缺 {miss}")

        rel_paths = []
        for line in body.split("\n"):
            m = re.match(r"^-\s+(.+?)（([a-z_]+)）：\[([^\]]+)\]\(([^)]+)\)", line.strip())
            if not m:
                if re.match(r"^-\s+[^\[]*：\[", line.strip()):
                    rep["E010"].append(f"{rel} 关系行格式：{line.strip()[:42]}")
                continue
            pid, path = m.group(2), m.group(4)
            if pid not in legal:
                rep["E030"].append(f"{rel} 谓词 {pid}")
                continue
            dom, rng = dom_range[pid]
            tdir = Path(path).parent.name
            ttype = next((k for k, v in dirs.items() if v == tdir), None)
            if ttype and (t not in dom or ttype not in rng):
                rep["E031"].append(
                    f"{rel} {pid}: {t}→{ttype}，表为 {'/'.join(dom)} → {'/'.join(rng)}")
            if not Path(ROOT / "03-knowledge" / "units" / tdir / Path(path).name).exists():
                rep["E009"].append(f"{rel} → {path}")
            rel_paths.append(path)

        if "### 参见" in body:
            tail = body.split("### 参见", 1)[1]
            for p in re.findall(r"\]\((\.\./\.\./units/[^)]+)\)", tail):
                if p in rel_paths:
                    rep["W003"].append(f"{rel} 参见重复 {Path(p).stem}")

        evf = EVID / f.parent.name / f"{f.stem}.md"
        code = "W006" if biblio_only else "W001"
        if not evf.exists():
            rep[code].append(f"{rel} 无证据表")
        else:
            rows = [l for l in evf.read_text(encoding="utf-8").split("\n") if l.startswith("| evd-")]
            if not rows:
                rep[code].append(f"{rel} 证据表 0 行")

    # 台账是准入记录，不是草稿：它的 type/sub_type 若越界，引用该条目的地方就无类可依。
    # E018/卡片的检查只覆盖 03-knowledge/units，台账一直是空白区——1.3.5 补上。
    for tp in sorted((ROOT / "04-processing" / "catalog").glob("*/triage.yml")):
        if tp.parent.name.startswith("_"):
            continue
        try:
            doc = yaml.safe_load(tp.read_text(encoding="utf-8")) or {}
        except Exception:
            rep["E001"].append(f"{tp.relative_to(ROOT)} 无法解析"); continue
        for it in doc.get("items") or []:
            t = (it.get("type") or "").strip()
            s = (it.get("sub_type") or "").strip()
            where = f"{tp.parent.name} {it.get('id')}「{it.get('surface')}」"
            if t and t not in typ:
                rep["E034"].append(f"{where} type={t}")
            elif t and s and s not in subs.get(t, set()):
                rep["E034"].append(f"{where} {t}.{s}")

    seen = set()
    for f in sorted(EVID.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        rel = f.relative_to(ROOT)
        for line in f.read_text(encoding="utf-8").split("\n"):
            if not line.startswith("| evd-"):
                continue
            c = [x.strip() for x in line.strip("|").split("|")]
            if len(c) != 9:
                rep["E021"].append(f"{rel} {len(c)} 列"); continue
            eid, ku, field, sid, span, quote, scope, grp, acc = c
            if not re.fullmatch(r"evd-[a-z0-9-]+-\d{3}", eid):
                rep["E023"].append(f"{rel} {eid}")
            if eid in seen:
                rep["E022"].append(f"{rel} {eid}")
            seen.add(eid)
            if not (ROOT / "03-knowledge" / (ku + ".md")).exists():
                rep["E024"].append(f"{rel} {ku}")
            if not re.fullmatch(r"ch\d\d( L\d+(–L\d+)?)?", span):
                rep["E025"].append(f"{rel} {span}")
            if not quote or quote in ("—", "-"):
                rep["E026"].append(f"{rel} {eid}")
            if scope not in SCOPES:
                rep["E028"].append(f"{rel} {scope}")
            if sid in groups and grp != groups[sid]:
                rep["E029"].append(f"{rel} {grp} ≠ {groups[sid]}")

    total = sum(len(v) for k, v in rep.items() if k.startswith("E"))
    warns = sum(len(v) for k, v in rep.items() if k.startswith("W"))
    for k in sorted(rep):
        if not rep[k]:
            continue
        print(f"\n[{k}] {CODES[k]}  ×{len(rep[k])}")
        for x in rep[k][:8]:
            print("   -", x)
        if len(rep[k]) > 8:
            print(f"   … 其余 {len(rep[k]) - 8} 条")
    print(f"\n合计：错误 {total} · 警告 {warns} · 卡片 {len(cards)} 张")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
