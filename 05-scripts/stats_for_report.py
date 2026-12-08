# -*- coding: utf-8 -*-
"""为专题建设报告出统计口径。

所有数字由本脚本从库内文件算出，报告正文与图表都只引用它的输出，
不手抄。用法：

    python 05-scripts/stats_for_report.py                     # 打印
    python 05-scripts/stats_for_report.py --json out.json     # 存盘

口径约定（与 01-rules/07-pipeline.md 一致）：
- 「本书」= sources.doc_id == margolin-world-design-history 的卡；
  信息图表史旧卡（doc_id 为 rendgen / nightingale 等）不计入本专题。
- 证据行按 evidence/*.md 的表格行计，不按 _review.yml 条目计。
- 关系边只计两端都在「本书」内的，跨专题边单列。
"""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
UNITS = ROOT / "03-knowledge" / "units"
EVID = ROOT / "03-knowledge" / "evidence"
CATALOG = ROOT / "04-processing" / "catalog"
BOOK = "margolin-world-design-history"

ROW = re.compile(r"^\|\s*(evd-[A-Za-z0-9\-]+)\s*\|\s*([^|]+?)\s*\|")


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", text, re.S)
    if not m:
        return {}, text
    return yaml.safe_load(m.group(1)) or {}, m.group(2)


def main():
    out = {}

    # ---------- 1. 来源 ----------
    reg = yaml.safe_load((ROOT / "02-sources" / "registry.yml").read_text(encoding="utf-8"))
    sources = reg["sources"]
    book_src = sources[BOOK]
    out["sources"] = {
        "total": len(sources),
        "ingested": [k for k, v in sources.items() if v.get("status") == "ingested"],
        "bibliographic_only": [k for k, v in sources.items() if v.get("status") == "bibliographic_only"],
        "chapters": [
            {"id": c["id"], "title": c["title"], "lines": c["lines"], "chars": c["chars"]}
            for c in book_src["chapters"]
        ],
        "lines_total": sum(c["lines"] for c in book_src["chapters"]),
        "chars_total": sum(c["chars"] for c in book_src["chapters"]),
        "bibliographic_status": book_src.get("bibliographic_status"),
    }

    # ---------- 2. 卡片 ----------
    cards = {}
    for f in sorted(UNITS.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        fm, body = frontmatter(f)
        doc_ids = {s.get("doc_id") for s in (fm.get("sources") or []) if isinstance(s, dict)}
        cards[f"units/{f.parent.name}/{f.stem}"] = {
            "type": fm.get("type"),
            "sub_type": fm.get("sub_type"),
            "status": fm.get("status"),
            "evidence_status": fm.get("evidence_status"),
            "confidence": fm.get("confidence"),
            "book": BOOK in doc_ids,
            "doc_ids": sorted(d for d in doc_ids if d),
            "title": fm.get("title"),
        }
    book_cards = {k: v for k, v in cards.items() if v["book"]}
    other_cards = {k: v for k, v in cards.items() if not v["book"]}

    by_type = Counter(v["type"] for v in book_cards.values())
    by_type_status = defaultdict(Counter)
    for v in book_cards.values():
        by_type_status[v["type"]][v["evidence_status"]] += 1
    out["cards"] = {
        "total_all": len(cards),
        "book": len(book_cards),
        "other": len(other_cards),
        "other_detail": sorted(other_cards),
        "by_type": dict(by_type.most_common()),
        "by_type_status": {k: dict(v) for k, v in by_type_status.items()},
        "type_status_totals": dict(Counter(v["evidence_status"] for v in book_cards.values())),
        "by_status": dict(Counter(v["status"] for v in book_cards.values())),
        "confidence": dict(Counter(v["confidence"] for v in book_cards.values())),
        "sub_types": dict(Counter(v["sub_type"] for v in book_cards.values()).most_common()),
    }

    # ---------- 3. 证据 ----------
    rows = []
    for f in sorted(EVID.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        for line in f.read_text(encoding="utf-8").split("\n"):
            m = ROW.match(line)
            if not m:
                continue
            parts = [p.strip() for p in line.strip().strip("|").split("|")]
            rows.append({
                "eid": m.group(1),
                "ku": m.group(2),
                "field": parts[2] if len(parts) > 2 else "",
                "source_id": parts[3] if len(parts) > 3 else "",
                "scope": parts[6] if len(parts) > 6 else "",
                "cells": len(parts),
            })
    book_rows = [r for r in rows if r["ku"] in book_cards]
    out["evidence"] = {
        "rows_all": len(rows),
        "rows_book": len(book_rows),
        "rows_other": len(rows) - len(book_rows),
        "by_scope": dict(Counter(r["scope"] for r in book_rows).most_common()),
        "by_field": dict(Counter(r["field"] for r in book_rows).most_common()),
        "by_source": dict(Counter(r["source_id"] for r in book_rows).most_common()),
        "cards_with_zero_rows": sorted(k for k in book_cards
                                       if not any(r["ku"] == k for r in book_rows)),
        "rows_per_card": round(len(book_rows) / max(1, len(book_cards)), 2),
        "bad_cell_count": sum(1 for r in book_rows if r["cells"] != 9),
    }

    # 判读
    rev_path = EVID / "_review.yml"
    reviews = yaml.safe_load(rev_path.read_text(encoding="utf-8")) or {}
    book_ids = {r["eid"] for r in book_rows}
    book_rev = {k: v for k, v in reviews.items() if k in book_ids}
    out["review"] = {
        "entries_all": len(reviews),
        "entries_book": len(book_rev),
        "reviewed_book": sum(1 for v in book_rev.values() if v.get("reviewed")),
        "by_support": dict(Counter(v.get("support_review") for v in book_rev.values())),
        "coverage_book": round(100.0 * len(book_rev) / max(1, len(book_rows)), 1),
        "dangling": sorted(k for k in reviews if k not in {r["eid"] for r in rows}),
    }

    # ---------- 4. 关系 ----------
    rel = json.loads((ROOT / "03-knowledge" / "relations.json").read_text(encoding="utf-8"))
    inside = [e for e in rel["edges"]
              if e["subject"] in book_cards and e["object"] in book_cards]
    crossing = [e for e in rel["edges"]
                if (e["subject"] in book_cards) != (e["object"] in book_cards)]
    out["relations"] = {
        "total_all": rel["total"],
        "inside_book": len(inside),
        "crossing": len(crossing),
        "supported": sum(1 for e in inside if e.get("status") == "supported"),
        "pending": sum(1 for e in inside if e.get("status") != "supported"),
        "by_predicate": dict(Counter(e["predicate"] for e in inside).most_common()),
        "by_predicate_zh": dict(Counter(e.get("label") or e["predicate"] for e in inside).most_common()),
        "missing_mirror_all": rel.get("missing_mirror"),
        "dangling_all": rel.get("dangling"),
        "edges": [
            {"s": e["subject"], "p": e["predicate"], "pz": e.get("label"), "o": e["object"],
             "status": e.get("status"), "mirrors": e.get("mirrors")}
            for e in rel["edges"]
        ],
    }

    # ---------- 5. 分类账 ----------
    batches = {}
    for p in sorted(CATALOG.glob("*/triage.yml")):
        batch = p.parent.name
        if batch.startswith("_"):
            continue
        d = yaml.safe_load(p.read_text(encoding="utf-8"))
        items = d.get("items") or []
        proposals = Counter(i.get("proposal") for i in items)
        st = Counter(i.get("status") for i in items)
        batches[batch] = {
            "total": len(items),
            "status": dict(st),
            "proposal": dict(proposals),
            "machine_accept": proposals.get("accept", 0),
            "human_only": sum(1 for i in items if i.get("proposal") == "hold"
                              and i.get("confidence") == "human"),
            "with_card": sum(1 for i in items if i.get("card")),
            "with_admission": sum(1 for i in items if (i.get("admission") or {}).get("assertion")),
        }
    out["triage"] = {
        "batches": batches,
        "total": sum(b["total"] for b in batches.values()),
        "status_all": dict(Counter(k for b in batches.values() for k, v in b["status"].items()
                                   for _ in range(v))),
        "machine_accept_all": sum(b["machine_accept"] for b in batches.values()),
    }

    # ---------- 6. 结构 ----------
    st_path = ROOT / "03-knowledge" / "structure" / "_index.json"
    if st_path.exists():
        st = json.loads(st_path.read_text(encoding="utf-8"))
        out["structure"] = {
            "keys": list(st)[:8],
            "topics": len(st.get("topics", [])) if isinstance(st.get("topics"), list) else st.get("topic_count"),
            "axes": len(st.get("axes", [])) if isinstance(st.get("axes"), list) else st.get("axis_count"),
        }

    text = json.dumps(out, ensure_ascii=False, indent=2)
    return out, text


if __name__ == "__main__":
    import sys
    data, text = main()
    if "--json" in sys.argv:
        p = Path(sys.argv[sys.argv.index("--json") + 1])
        p.write_text(text, encoding="utf-8")
        print("wrote", p)
    key = lambda k: data.get(k)
    print("来源", data["sources"]["total"], "个（ingested",
          len(data["sources"]["ingested"]), "）；三章",
          data["sources"]["lines_total"], "行 /",
          data["sources"]["chars_total"], "字符")
    print("卡片 全部", data["cards"]["total_all"], "= 本书", data["cards"]["book"],
          "+ 他专题", data["cards"]["other"])
    print("  类型", data["cards"]["by_type"])
    print("  状态", data["cards"]["type_status_totals"])
    print("证据 全部", data["evidence"]["rows_all"], "= 本书", data["evidence"]["rows_book"],
          "+ 他", data["evidence"]["rows_other"], "；每卡均", data["evidence"]["rows_per_card"])
    print("判读", data["review"])
    print("关系 全部", data["relations"]["total_all"], "= 本书内",
          data["relations"]["inside_book"], "；supported", data["relations"]["supported"])
    print("  谓词", data["relations"]["by_predicate_zh"])
    print("台账", data["triage"]["total"], data["triage"]["status_all"])
    for b, v in data["triage"]["batches"].items():
        print("   ", b, v)
    print("结构", data.get("structure"))
