#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""关系规范化与图谱（手册 7.2 / 7.3）。

    python 05-scripts/graph.py

做三件事：
  1. 把 42 张卡正文「## 关系」的行解析成边
  2. 正反谓词归一到同一张边，去重（双向都写，机器只存一条）
  3. 生成 03-knowledge/{relations.json, graph.json, graph.html}

不做的事：不判关系方向、不判谓词选得对不对。谓词合法性由 validate.py 查，
关系是否成立由 _relation_reviews.jsonl 门禁——本脚本只读它，不改判。
"""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "03-knowledge" / "units"
KNOW = ROOT / "03-knowledge"
REVIEWS = KNOW / "evidence" / "_relation_reviews.jsonl"

REL = re.compile(r"^-\s+(?P<label>.+?)（(?P<pred>[a-z_]+)）：\[(?P<title>[^\]]+)\]\((?P<path>[^)]+)\)")


def split(t):
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", t, re.S)
    return (yaml.safe_load(m.group(1)) or {}), m.group(2)


def orient(key, other, t, inv):
    """把一行关系定成 (主语, 宾语)。

    对称谓词（`contemporary_with`，其 inverse 就是它自己）两端写法等价：
    「thonre 与折椅同时」和「折椅与 throne 同时」是同一件事。
    不按字典序归一，两端各写一次就会得到两条反向边，各自缺镜像。
    第 2 章五卡试点建出第一个实例才暴露（报「缺镜像 2」）。
    """
    if t["inverse"] == t["id"]:
        return tuple(sorted((key, other)))
    return (key, other) if not inv else (other, key)


def load_preds():
    d = yaml.safe_load((ROOT / "01-rules" / "predicates.yml").read_text(encoding="utf-8"))
    canon, zh = {}, {}
    for g in d["groups"]:
        for t in g["types"]:
            canon[t["id"]] = (t, False)
            # 自反谓词不可再登记 inverse：同名会覆盖成 (t, True)，方向全反。
            if t["inverse"] != t["id"]:
                canon[t["inverse"]] = (t, True)
            zh[t["id"]] = t["name_zh"]
            zh[t["inverse"]] = t["inverse_zh"]
    return canon, zh


def main():
    canon, zh = load_preds()
    nodes, edges = {}, {}
    raws = []
    for f in sorted(UNITS.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        fm, body = split(f.read_text(encoding="utf-8"))
        key = f"units/{f.parent.name}/{f.stem}"
        nodes[key] = {"id": key, "title": fm.get("title"), "type": fm.get("type"),
                      "sub_type": fm.get("sub_type"), "status": fm.get("status"),
                      "evidence_status": fm.get("evidence_status")}
        if "## 关系" not in body:
            continue
        sec = body.split("## 关系", 1)[1].split("\n## ", 1)[0]
        for line in sec.split("\n"):
            m = REL.match(line.strip())
            if not m:
                continue
            pred = m.group("pred")
            if pred not in canon:
                continue
            t, inv = canon[pred]
            other = f"units/{Path(m.group('path')).parent.name}/{Path(m.group('path')).stem}"
            subj, obj = orient(key, other, t, inv)
            base = t["id"]
            eid = f"{subj}|{base}|{obj}"
            raws.append({"from": key, "pred": pred, "to": other})
            if eid in edges:
                edges[eid]["mirrors"] += 1
                edges[eid]["written"].append(pred)
                continue
            edges[eid] = {"subject": subj, "predicate": base, "label": zh[base],
                          "object": obj, "mirrors": 0, "written": [pred],
                          "note": line.strip().split("。", 1)[1] if "。" in line else ""}

    # 镜像检查：同一条边两个端点都应写一次
    by_pair = defaultdict(list)
    for e in edges.values():
        by_pair[(e["subject"], e["predicate"], e["object"])].append(e)
    missing = [k for k, v in by_pair.items() if sum(x["mirrors"] + 1 for x in v) < 2]

    # 关系门禁
    reviewed = set()
    if REVIEWS.exists():
        for line in REVIEWS.read_text(encoding="utf-8").split("\n"):
            line = line.strip()
            if not line:
                continue
            try:
                d = json.loads(line)
            except Exception:
                continue
            if d.get("verdict") == "supported" and d.get("reviewed"):
                reviewed.add((d.get("subject"), d.get("predicate"), d.get("object")))

    out = []
    for e in edges.values():
        e2 = dict(e)
        e2["status"] = "supported" if (e["subject"], e["predicate"], e["object"]) in reviewed else "pending"
        out.append(e2)
    out.sort(key=lambda x: (x["status"] != "supported", x["subject"], x["predicate"]))

    dangling = [e for e in out if e["subject"] not in nodes or e["object"] not in nodes]
    (KNOW / "relations.json").write_text(
        json.dumps({"generated": __import__("datetime").datetime.now().isoformat(timespec="seconds"),
                    "total": len(out), "supported": sum(1 for e in out if e["status"] == "supported"),
                    "pending": sum(1 for e in out if e["status"] == "pending"),
                    "missing_mirror": len(missing), "dangling": len(dangling),
                    "edges": out}, ensure_ascii=False, indent=2), encoding="utf-8")

    graph = {"nodes": list(nodes.values()),
             "edges": [{"source": e["subject"], "target": e["object"],
                        "label": e["predicate"], "status": e["status"]} for e in out]}
    (KNOW / "graph.json").write_text(json.dumps(graph, ensure_ascii=False, indent=2), encoding="utf-8")

    rows = "\n".join(
        f"<tr><td>{e['label']}</td><td>{e['predicate']}</td><td>{e['subject']}</td>"
        f"<td>{e['object']}</td><td>{e['status']}</td><td>{e['mirrors']}</td></tr>"
        for e in out)
    html = f"""<!doctype html><meta charset="utf-8">
<title>关系表 · my-agent</title>
<style>body{{font:14px/1.6 -apple-system,"Segoe UI",sans-serif;margin:24px}}
table{{border-collapse:collapse;width:100%}}td,th{{border:1px solid #ddd;padding:4px 8px}}
th{{background:#f6f6f6;text-align:left}}.pending{{color:#888}}</style>
<h1>关系表（{len(out)} 条 · supported {sum(1 for e in out if e["status"] == "supported")}
 · pending {sum(1 for e in out if e["status"] == "pending")}）</h1>
<p>生成物，勿手改。缺镜像 {len(missing)}，悬空 {len(dangling)}。</p>
<table><tr><th>谓词</th><th>id</th><th>主语</th><th>宾语</th><th>门禁</th><th>镜像</th></tr>
{rows}</table>"""
    (KNOW / "graph.html").write_text(html, encoding="utf-8")

    print(f"边 {len(out)}（supported {sum(1 for e in out if e['status']=='supported')}"
          f" / pending {sum(1 for e in out if e['status']=='pending')}）"
          f" · 缺镜像 {len(missing)} · 悬空 {len(dangling)} · 节点 {len(nodes)}")
    print("谓词使用：" + "、".join(f"{k} {v}" for k, v in
                             Counter(e["predicate"] for e in out).most_common(8)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
