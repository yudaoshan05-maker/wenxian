# -*- coding: utf-8 -*-
"""把人工裁定排版写入 _review.yml，并出字段—证据缺口报告。

脚本只排版：不改裁定、不改卡片、不补证据行、不把 partial 抬成 confirmed。
用法：
    python 05-scripts/apply_reviews.py --batch ch04-ch05 --report-only
    python 05-scripts/apply_reviews.py --batch ch06 [--dry-run | --report-only]
    python 05-scripts/apply_reviews.py --batch ch07 [--dry-run | --report-only]

批次配置见 BATCHES。裁定数据放在 05-scripts/_<batch>_reviews.py，含
SPECIAL / HINTS / GAPS，可选 SPECIAL_KIND / REPORT（不给则用 BATCHES 里的默认）。
"""
import argparse
import importlib.util
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "05-scripts"))

REVIEW = ROOT / "03-knowledge/evidence/_review.yml"

# ---------------------------------------------------------------------------
# 批次配置：新增章节只需在此登记 + 写一份 _<batch>_reviews.py，不改排版逻辑。
# ---------------------------------------------------------------------------
BATCHES = {
    "ch04-ch05": {
        "verdicts": "_ch04_ch05_reviews.py",
        "chapters": [("ch04", 4), ("ch05", 5)],
        "gap_report": "04-processing/reports/ch04-ch05-evidence-gaps.md",
        "label": "第 4、5 章",
        "version": "1.3.11",
        "head_label": "1.3.11 第 4、5 章精读后",
        "sheet_line": "`_ch04-ch05-review-sheet.txt`（822 行 / 71 卡 / 344 证据行）",
        "quote_note": "ch04 157 条、ch05 187 条，全绿",
        "special_kind": {
            "evd-carolingian-minuscule-002": "引文只截一句，字段另有两点未证",
            "evd-islamic-aniconic-decoration-006": "年代与罗马对比两句不在引文中",
            "evd-arabic-calligraphy-standardization-006": "对象对、事实不对（证人物身份而非改良工具）",
            "evd-islamic-glazed-ceramics-006": "只证药罐定义，不证 15 世纪传播",
            "evd-islamic-automatic-control-004": "不证「首个风力驱动喷泉」",
            "evd-lucas-industrial-milling-004": "证研究问题意识，非「调查」这一概括",
            "evd-thule-culture-001": "对象错配：period 实为多塞特文化时段",
        },
        "section_intro":
            "字段里写有明确论断、但本卡没有证据行覆盖。这些**不是**可以靠再填一条判读补上的，\n"
            "而是本章取证时就没有落行；按手册「不删只标」登记，供下一轮回到原文补证或收窄字段措辞。",
        "gap_intro":
            "包含「整字段无行」与「有行但只证了一部分」两类；后者是逐行审读 822 行对照表时发现的，\n"
            "判读 note 里已逐条写明证面边界。",
        "field_empty_note":
            "这一类比「某字段里少半句」更硬：整个字段在证据表里没有任何同名行。\n"
            "其中 4 处是本轮第二轮复查才补登记的（viking-longship / trebuchet /\n"
            "cathedral-design-team / book-of-knowledge-mechanical-devices）。",
        "gap_section_title": "3B 全集：字段内未覆盖的论断",
        "gap_count_suffix": "，含 3A",
        "gap_column_head": "缺证据行覆盖的论断",
        "status_note":
            "历史章节约 900 行证据仍未判读，属既有欠账，本轮未代判；"
            "`--semantic` 门禁因此仍会红。",
        "extra": [],
    },
    "ch06": {
        "verdicts": "_ch06_reviews.py",
        "chapters": [("ch06", 7)],
        "gap_report": "04-processing/reports/ch06-evidence-gaps.md",
        "label": "第 6 章",
        "version": "1.3.12",
        "head_label": "1.3.12 第 6 章精读后",
        "sheet_line": "`ch06-review-sheet.txt`（638 行 / 52 卡 / 241 证据行）",
        "quote_note": "ch06 七批共 241 条引文逐字比对，241 匹配 / 0 不匹配",
        "special_kind": None,          # 取自 _ch06_reviews.SPECIAL_KIND
        "gap_intro": None,             # 取自 _ch06_reviews.REPORT
        "field_empty_note": None,
        "gap_section_title": None,
        "gap_count_suffix": "",
        "gap_column_head": None,
        "status_note": None,
        "extra": None,
    },
    "ch10": {
        "verdicts": "_ch10_re_reviews.py",
        "chapters": [("ch10", 0)],
        "files": ["_ch10_re_w1.py", "_ch10_re_w2.py", "_ch10_re_w3.py",
                  "_ch10_re_w4.py", "_ch10_re_w5.py", "_ch10_re_w6.py",
                  "_ch10_re_w7.py"],
        "gap_report": "04-processing/reports/ch10-re-evidence-gaps.md",
        "label": "第 10 章",
        "version": "1.3.18",
        "head_label": "1.3.18 第 10 章精读后",
        "sheet_line": "`ch10-re-review-sheet.txt`（175 卡 / 506 证据行）",
        "quote_note": "ch10 七批共 506 条引文逐字比对，506 匹配 / 0 不匹配",
        "special_kind": None,
        "gap_intro": None,
        "field_empty_note": None,
        "gap_section_title": None,
        "gap_count_suffix": "",
        "gap_column_head": None,
        "status_note": None,
        "extra": None,
    },
    "ch11": {
        "verdicts": "_ch11_re_reviews.py",
        "chapters": [("ch11", 0)],
        "files": ["_ch11_re_w1.py", "_ch11_re_w2.py", "_ch11_re_w3.py",
                  "_ch11_re_w4.py", "_ch11_re_w5.py", "_ch11_re_w6.py",
                  "_ch11_re_w7.py", "_ch11_re_w8.py", "_ch11_re_w9.py",
                  "_ch11_re_w10.py", "_ch11_re_w11.py"],
        "gap_report": "04-processing/reports/ch11-re-evidence-gaps.md",
        "label": "第 11 章",
        "version": "1.3.18",
        "head_label": "1.3.18 第 11 章精读后",
        "sheet_line": "`ch11-re-review-sheet.txt`（208 卡 / 715 证据行）",
        "quote_note": "ch11 十一批共 715 条引文逐字比对，715 匹配 / 0 不匹配",
        "special_kind": None,
        "gap_intro": None,
        "field_empty_note": None,
        "gap_section_title": None,
        "gap_count_suffix": "",
        "gap_column_head": None,
        "status_note": None,
        "extra": None,
    },
    "ch07": {
        "verdicts": "_ch07_reviews.py",
        "chapters": [("ch07", 10)],
        "gap_report": "04-processing/reports/ch07-evidence-gaps.md",
        "label": "第 7 章",
        "version": "1.3.13",
        "head_label": "1.3.13 第 7 章精读后",
        "sheet_line": "`ch07-review-sheet.txt`（996 行 / 68 卡 / 396 证据行）",
        "quote_note": "ch07 十批共 396 条引文逐字比对，396 匹配 / 0 不匹配",
        "special_kind": None,          # 取自 _ch07_reviews.SPECIAL_KIND
        "gap_intro": None,             # 取自 _ch07_reviews.REPORT
        "field_empty_note": None,
        "gap_section_title": None,
        "gap_count_suffix": "",
        "gap_column_head": None,
        "status_note": None,
        "extra": None,
    },
    "ch08": {
        "verdicts": "_ch08_reviews.py",
        "chapters": [("ch08", 11)],
        "gap_report": "04-processing/reports/ch08-evidence-gaps.md",
        "label": "第 8 章",
        "version": "1.3.14",
        "head_label": "1.3.14 第 8 章精读后",
        "sheet_line": "`ch08-review-sheet.txt`（1282 行 / 108 卡 / 479 证据行）",
        "quote_note": "ch08 十一批共 479 条引文逐字比对，479 匹配 / 0 不匹配",
        "special_kind": None,
        "gap_intro": None,
        "field_empty_note": None,
        "gap_section_title": None,
        "gap_count_suffix": "",
        "gap_column_head": None,
        "status_note": None,
        "extra": None,
    },
    "ch09": {
        "verdicts": "_ch09_reviews.py",
        "chapters": [("ch09", 5)],
        "gap_report": "04-processing/reports/ch09-evidence-gaps.md",
        "label": "第 9 章",
        "version": "1.3.15",
        "head_label": "1.3.15 第 9 章精读后",
        "sheet_line": "`ch09-review-sheet.txt`（逐小节精读字段—引文对照表）",
        "quote_note": "ch09 各批引文逐字比对原文",
        "special_kind": None,
        "gap_intro": None,
        "field_empty_note": None,
        "gap_section_title": None,
        "gap_count_suffix": "",
        "gap_column_head": None,
        "status_note": None,
        "extra": None,
    },
    "ch03-re": {
        "verdicts": "_ch03_re_reviews.py",
        "chapters": [("ch03", 0)],
        "files": ["_ch03_re_w1.py", "_ch03_re_w2.py", "_ch03_re_w3.py"],
        "gap_report": "04-processing/reports/ch03-re-evidence-gaps.md",
        "label": "第 3 章（重读）",
        "version": "1.3.16",
        "head_label": "1.3.16 第 3 章重读后",
        "sheet_line": "`ch03-re-review-sheet.txt`（58 卡 / 151 证据行）",
        "quote_note": "ch03 重读三批 151 条引文逐字比对，151 匹配 / 0 不匹配",
        "special_kind": None,
        "gap_intro": None,
        "field_empty_note": None,
        "gap_section_title": None,
        "gap_count_suffix": "",
        "gap_column_head": None,
        "status_note": None,
        "extra": None,
    },
    "ch04-re": {
        "verdicts": "_ch04_re_reviews.py",
        "chapters": [("ch04", 0)],
        "files": ["_ch04_re_w1.py", "_ch04_re_w2.py", "_ch04_re_w3.py", "_ch04_re_w4.py"],
        "gap_report": "04-processing/reports/ch04-re-evidence-gaps.md",
        "label": "第 4 章（重读）",
        "version": "1.3.16",
        "head_label": "1.3.16 第 4 章重读后",
        "sheet_line": "`ch04-re-review-sheet.txt`（75 卡 / 258 证据行）",
        "quote_note": "ch04 重读四批 258 条引文逐字比对，258 匹配 / 0 不匹配",
        "special_kind": None,
        "gap_intro": None,
        "field_empty_note": None,
        "gap_section_title": None,
        "gap_count_suffix": "",
        "gap_column_head": None,
        "status_note": None,
        "extra": None,
    },
    "ch07-re": {
        "verdicts": "_ch07_re_reviews.py",
        "chapters": [("ch07", 0)],
        "files": ["_ch07_re_w1.py", "_ch07_re_w2.py", "_ch07_re_w3.py", "_ch07_re_w4.py",
                  "_ch07_re_w5.py", "_ch07_re_w6.py", "_ch07_re_w7.py"],
        "gap_report": "04-processing/reports/ch07-re-evidence-gaps.md",
        "label": "第 7 章（重读）",
        "version": "1.3.17",
        "head_label": "1.3.17 第 7 章重读后",
        "sheet_line": "`ch07-re-review-sheet.txt`（162 卡 / 243 证据行）",
        "quote_note": "ch07 重读七批 243 条引文逐字比对，243 匹配 / 0 不匹配",
        "special_kind": None,
        "gap_intro": None,
        "field_empty_note": None,
        "gap_section_title": None,
        "gap_count_suffix": "",
        "gap_column_head": None,
        "status_note": None,
        "extra": None,
    },
    "ch06-re": {
        "verdicts": "_ch06_re_reviews.py",
        "chapters": [("ch06", 0)],
        "files": ["_ch06_re_w1.py", "_ch06_re_w2.py", "_ch06_re_w3.py", "_ch06_re_w4.py",
                  "_ch06_re_w5.py", "_ch06_re_w6.py", "_ch06_re_w7.py", "_ch06_re_w8.py",
                  "_ch06_re_w9.py", "_ch06_re_w10.py", "_ch06_re_w11.py"],
        "gap_report": "04-processing/reports/ch06-re-evidence-gaps.md",
        "label": "第 6 章（重读）",
        "version": "1.3.16",
        "head_label": "1.3.16 第 6 章重读后",
        "sheet_line": "`ch06-re-review-sheet.txt`（205 卡 / 393 证据行）",
        "quote_note": "ch06 重读十一批 393 条引文逐字比对，393 匹配 / 0 不匹配",
        "special_kind": None,
        "gap_intro": None,
        "field_empty_note": None,
        "gap_section_title": None,
        "gap_count_suffix": "",
        "gap_column_head": None,
        "status_note": None,
        "extra": None,
    },
    "ch05-re": {
        "verdicts": "_ch05_re_reviews.py",
        "chapters": [("ch05", 0)],
        "files": ["_ch05_re_w1.py", "_ch05_re_w2.py", "_ch05_re_w3.py", "_ch05_re_w4.py"],
        "gap_report": "04-processing/reports/ch05-re-evidence-gaps.md",
        "label": "第 5 章（重读）",
        "version": "1.3.16",
        "head_label": "1.3.16 第 5 章重读后",
        "sheet_line": "`ch05-re-review-sheet.txt`（56 卡 / 148 证据行）",
        "quote_note": "ch05 重读四批 148 条引文逐字比对，148 匹配 / 0 不匹配",
        "special_kind": None,
        "gap_intro": None,
        "field_empty_note": None,
        "gap_section_title": None,
        "gap_count_suffix": "",
        "gap_column_head": None,
        "status_note": None,
        "extra": None,
    },
}


def load_verdicts(cfg):
    f = ROOT / "05-scripts" / cfg["verdicts"]
    s = importlib.util.spec_from_file_location("verdicts", f)
    V = importlib.util.module_from_spec(s)
    s.loader.exec_module(V)
    return V


def load_items(cfg):
    out = []
    if cfg.get("files"):                      # 显式文件清单（重读批次用）
        for name in cfg["files"]:
            f = ROOT / "05-scripts" / name
            s = importlib.util.spec_from_file_location(f"d_{name}", f)
            m = importlib.util.module_from_spec(s)
            s.loader.exec_module(m)
            for it in m.ITEMS:
                out.append((cfg["chapters"][0][0], it))
        return out
    for ch, waves in cfg["chapters"]:
        for w in range(1, waves + 1):
            f = ROOT / f"05-scripts/_{ch}_w{w}.py"
            s = importlib.util.spec_from_file_location(f"d_{ch}_{w}", f)
            m = importlib.util.module_from_spec(s)
            s.loader.exec_module(m)
            for it in m.ITEMS:
                out.append((ch, it))
    return out


def clean(s, n=38):
    s = " ".join(str(s).split())
    s = s.replace('"', "").replace("'", "")
    return s[:n] + ("…" if len(s) > n else "")


def opt(V, cfg, name):
    """裁定模块里的可选配置优先，其次用批次默认。"""
    r = getattr(V, "REPORT", {}) or {}
    v = getattr(V, name, None)
    if v is None:
        v = r.get(name.lower())
    if v is None:
        v = cfg.get(name.lower())
    return v


def render_report(cfg, V, rows, dist, special_hit, hint_hit,
                  field_empty, existing, gap_path):
    kind = opt(V, cfg, "SPECIAL_KIND") or {}
    sheet_line = cfg["sheet_line"]
    quote_note = cfg["quote_note"]
    section_intro = opt(V, cfg, "section_intro") or ""
    gap_intro = opt(V, cfg, "gap_intro") or ""
    field_empty_note = opt(V, cfg, "field_empty_note") or ""
    gap_title = opt(V, cfg, "gap_section_title") or "3B 全集：字段内未覆盖的论断"
    gap_suffix = opt(V, cfg, "gap_count_suffix")
    if gap_suffix is None:
        gap_suffix = "，含 3A"
    gap_head = opt(V, cfg, "gap_column_head") or "缺证据行覆盖的论断"
    status_note = opt(V, cfg, "status_note") or ""
    extra = opt(V, cfg, "extra") or []
    n_partial = len(special_hit)

    lines = [
        f"# {cfg['label']}证据判读：裁定与边界发现",
        "",
        f"> 2026-12-07 · {cfg['version']} · 逐小节精读{cfg['label']}后的行级语义判读。",
        f"> 判读对象：{sheet_line}。",
        f"> 引文真实性由 `verify_quotes.py` 在落盘时逐字比对原文（{quote_note}）；",
        "> 本轮判的是**语义对位**：引文是否真的支撑该字段那句陈述。",
        "",
        "## 一、裁定分布",
        "",
        f"- 共 {len(rows)} 行；`supports / confirmed` **{dist.get(('supports','confirmed'),0)}** 行，"
        f"`partial / pending` **{n_partial}** 行。",
        f"- 有证面边界提示（引文复用、转述、译名、残句、归纳、缺口）的行：**{len(hint_hit)}** 行。",
        f"- 落盘文件：`03-knowledge/evidence/_review.yml`（原有 {len(existing)} 条保留不动）。",
        "- **不做的三件事**：不伪造证据行、不改卡片字段、不把 partial 抬成 confirmed 去凑绿。",
        "",
        f"## 二、{n_partial} 条 partial / pending（真实错配，不是数量不足）",
        "",
        "| 证据 ID | 问题类型 | 说明 |",
        "|---|---|---|",
    ]
    for eid, (st, sr, note) in V.SPECIAL.items():
        lines.append(f"| `{eid}` | {kind.get(eid,'')} | {note.replace(chr(10),' ')[:150]}… |")
    lines += [
        "",
        f"这 {n_partial} 张卡因「整卡取最低」仍判 `unverified`，是正确的拦截，不是脚本故障。",
        "",
        "## 三、字段—证据缺口（只报不改）",
        "",
        section_intro,
        f"### 3A 整字段无证据行（{len(field_empty)} 处，机械检出 + 逐卡自查）",
        "",
        field_empty_note,
        "",
        "| 章节 | 卡片 | 无证据行的字段 |",
        "|---|---|---|",
    ]
    for ch, slug, f in field_empty:
        lines.append(f"| {ch} | `{slug}` | `{f}` |")
    lines += [
        "",
        f"### {gap_title}（{len(V.GAPS)} 条{gap_suffix}）",
        "",
        gap_intro,
        "",
        f"| 卡片 | 字段 | {gap_head} | 原文位置 |",
        "|---|---|---|---|",
    ]
    for slug, field, what, loc in V.GAPS:
        lines.append(f"| `{slug}` | `{field}` | {what} | {loc} |")
    lines += [
        "",
        "## 四、判读后的状态口径",
        "",
        "- `status.py` 只消费 `_review.yml`；`_claim_reviews.jsonl` 当前为空、不参与派生。",
        "- 派生规则：一张卡**所有**证据行都 `reviewed + confirmed + supports` 才升 `source_backed`；",
        "  任一行 pending 即整卡 `unverified`（`low`）。",
        "- 全库 Margolin 中译本属同一 `independence_group`，上限为 `source_backed`，不外推独立多源。",
        f"- {status_note}",
        "",
    ]
    if extra:
        lines += list(extra) + [""]
    gap_path.write_text("\n".join(lines), encoding="utf-8")


def update_head(cfg, text, all_evidence, existing, rows, dist,
                special_hit, V):
    """把过时的「# 现状（…）」说明块换成当前批次口径，保留其余注释。"""
    new_head = (
        f"# 现状（2026-12-07 · {cfg['head_label']}）：\n"
        f"#   全库证据行 {all_evidence} 行；已判读 {len(existing) + len(rows)} 行"
        f"（原有 {len(existing)} + 本轮 {len(rows)}）。\n"
        f"#   本轮 {len(rows)} 行逐行语义判读："
        f"{dist.get(('supports','confirmed'),0)} confirmed / {len(special_hit)} partial"
        f"（另 {len(V.HINTS)} 行带证面边界提示）。\n"
        f"#   历史章节的未判行仍缺省 = pending，未在本轮代判。\n"
        f"#   {len(special_hit)} 条 partial 与 {len(V.GAPS)} 条「字段—证据缺口」见 "
        f"{cfg['gap_report']}。\n"
        f"#\n"
    )
    m = re.search(r"# 现状（.*?）：", text)
    if not m:
        return text
    start = m.start()
    anchor = text.find("# 示范两卡选", start)
    if anchor < 0:
        return text
    return text[:start] + new_head + text[anchor:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", choices=sorted(BATCHES), default="ch04-ch05",
                    help="判读批次；默认 ch04-ch05，保持原有可重跑行为")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--report-only", action="store_true",
                    help="只重生成缺口报告与修正后的 note，不重复追加 _review.yml 条目")
    a = ap.parse_args()

    cfg = BATCHES[a.batch]
    V = load_verdicts(cfg)
    gap_path = ROOT / cfg["gap_report"]
    items = load_items(cfg)

    # 机械口径：正文字段在证据表里没有任何同名行的，单列为 3A 类缺口
    field_empty = []
    for ch, it in items:
        evf = {e[0] for e in it["evidence"]}
        for f, _ in it["fields"]:
            if f not in evf:
                field_empty.append((ch, it["slug"], f))
    existing = yaml.safe_load(REVIEW.read_text(encoding="utf-8")) or {}
    rows = []
    special_hit, hint_hit = set(), set()

    for ch, it in items:
        for i, ev in enumerate(it["evidence"], 1):
            field, line, quote = ev[0], ev[1], ev[2]
            eid = f"evd-{it['slug']}-{i:03d}"
            if eid in V.SPECIAL:
                stance, sr, note = V.SPECIAL[eid]
                special_hit.add(eid)
            else:
                stance, sr = "supports", "confirmed"
                note = (f"{line} 引文「{clean(quote)}」逐字见于 {ch} 原文，"
                        f"直接支撑 {field} 字段中与之对应的这一要点；本行不外推字段内其他论断。")
                if eid in V.HINTS:
                    note += " " + V.HINTS[eid]
                    hint_hit.add(eid)
            rows.append({
                eid: {
                    "claim_ids": [],
                    "stance": stance,
                    "support_review": sr,
                    "reviewed": True,
                    "review_method": "LLM_semantic_reading",
                    "note": note,
                }
            })

    unknown_special = sorted(set(V.SPECIAL) - special_hit)
    unknown_hints = sorted(set(V.HINTS) - hint_hit)
    if unknown_special or unknown_hints:
        print("裁定里有找不到的证据 ID：", unknown_special, unknown_hints)
        return 1
    kind = opt(V, cfg, "SPECIAL_KIND") or {}
    unknown_kind = sorted(set(V.SPECIAL) - set(kind))
    if unknown_kind:
        print("SPECIAL_KIND 缺类型标签：", unknown_kind)
        return 1
    overlap = set(existing) & {list(r)[0] for r in rows}
    if overlap and not (a.report_only or a.dry_run):
        print("与已有判读冲突：", sorted(overlap)[:5])
        return 1

    dist = Counter((list(r.values())[0]["stance"], list(r.values())[0]["support_review"]) for r in rows)
    print(f"[{a.batch}] 新增裁定 {len(rows)} 行：{dict(dist)}")
    print(f"  其中 partial/pending {len(special_hit)} 行，证面提示 {len(hint_hit)} 行")
    if a.dry_run:
        return 0

    text = REVIEW.read_text(encoding="utf-8")
    all_evidence = sum(1 for p in (ROOT / "03-knowledge/evidence").rglob("*.md")
                       for l in p.read_text(encoding="utf-8").split("\n")
                       if l.startswith("| evd-"))

    if not a.report_only:
        text = update_head(cfg, text, all_evidence, existing, rows, dist, special_hit, V)
        chunks = []
        for r in rows:
            chunks.append(yaml.safe_dump(r, allow_unicode=True, sort_keys=False,
                                        width=10 ** 6, default_flow_style=False))
        text = text.rstrip("\n") + "\n\n" + "\n".join(chunks)
        REVIEW.write_text(text, encoding="utf-8")
        print(f"已写入 {REVIEW.relative_to(ROOT)}")
    else:
        print("--report-only：不改动 _review.yml，只重生成缺口报告")

    render_report(cfg, V, rows, dist, special_hit, hint_hit,
                  field_empty, existing, gap_path)
    print(f"已写入 {gap_path.relative_to(ROOT)}（3A {len(field_empty)} 处 / 3B {len(V.GAPS)} 条）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
