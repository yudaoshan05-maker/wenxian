#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""统一只读检查（手册 十 / 8.4）。

    python 05-scripts/check_pipeline.py               # 机械检查
    python 05-scripts/check_pipeline.py --semantic    # 另要求支持已核准
    python 05-scripts/check_pipeline.py --transcription

放行顺序：来源 → 准入与建卡 → 证据 → 状态 → 关系与结构 → 回归。
本脚本只读，不写任何文件；非零即必须处理。
"""
import argparse
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "05-scripts"
KNOW = ROOT / "03-knowledge"
CAT = ROOT / "04-processing" / "catalog"


def run(args):
    p = subprocess.run([sys.executable] + args, cwd=ROOT, capture_output=True, text=True)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def stale(target, sources):
    if not target.exists():
        return f"{target.relative_to(ROOT)} 不存在"
    t = target.stat().st_mtime
    for s in sources:
        if s.exists() and s.stat().st_mtime > t:
            return f"{target.relative_to(ROOT)} 过期（{s.name} 比它新）"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--semantic", action="store_true")
    ap.add_argument("--transcription", action="store_true")
    a = ap.parse_args()
    fails, notes = [], []

    code, out = run(["05-scripts/validate.py"])
    if code != 0:
        fails.append("格式校验未通过（validate.py 非零）")
    notes.append("格式校验：" + ("通过" if code == 0 else "未通过"))

    # 类型与字段适配（1.3.5 接入）：validate 只看 15 类与子类枚举，
    # 看不到「台账与所挂卡不同型」「证据 field 在卡里没有锚点」这两类账实不符。
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tf:
        tmp = tf.name
    code, out = run(["05-scripts/adapt_types.py", "--check", "--json", tmp])
    hard = {}
    if code == 0:
        try:
            d = json.loads(Path(tmp).read_text(encoding="utf-8"))
            for k in ("card_type_illegal", "card_subtype_illegal", "triage_type_illegal",
                      "triage_subtype_illegal", "triage_subtype_stale",
                      "triage_card_type_mismatch"):
                n = len(d["checks"].get(k) or [])
                if n:
                    hard[k] = n
            n = len(d.get("evidence_field_mismatch") or [])
            if n:
                hard["evidence_field_mismatch"] = n
            notes.append("类型与字段适配：" + ("无硬错" if not hard else
                                              "、".join(f"{k} {v}" for k, v in hard.items())))
        except Exception as e:  # noqa: BLE001
            fails.append(f"类型适配审查输出无法解析：{e}")
    else:
        fails.append("类型适配审查未运行")
    Path(tmp).unlink(missing_ok=True)
    if hard:
        fails.append("类型适配硬错：" + "、".join(f"{k} {v}" for k, v in hard.items()))

    q = CAT / "_quarantine.yml"
    if q.exists():
        cards = (yaml.safe_load(q.read_text(encoding="utf-8")) or {}).get("cards", [])
        notes.append(f"隔离区 {len(cards)} 张（不计入主库；按章标注见 catalog/_quarantine.yml）")

    adm = CAT / "card-admission.yml"
    if adm.exists():
        rows = (yaml.safe_load(adm.read_text(encoding="utf-8")) or {}).get("cards", [])
        need = [r["slug"] for r in rows if r.get("role") == "needs_review"]
        if need:
            msg = f"准入未裁定 {len(need)} 张（role=needs_review，须逐条重判角色与四问）"
            if a.semantic:
                fails.append(msg)
            else:
                notes.append(msg + " — 语义项，--semantic 才拦")

    for tgt, srcs, name in [
        (KNOW / "units" / "_index.json", list((KNOW / "units").rglob("*.md")), "知识元索引"),
        (KNOW / "relations.json", list((KNOW / "units").rglob("*.md")), "关系导出"),
        (KNOW / "graph.json", list((KNOW / "units").rglob("*.md")), "图谱导出"),
        (KNOW / "structure" / "_index.json",
         list((KNOW / "structure").rglob("*.md")), "结构索引"),
    ]:
        msg = stale(tgt, srcs)
        if msg:
            fails.append(f"{name}：{msg}")

    code, out = run(["05-scripts/status.py", "--check"])
    if code != 0:
        fails.append("派生状态未写回（status.py --check 非零）")
    notes.append("状态派生：" + ("一致" if code == 0 else "不一致"))

    rel = KNOW / "relations.json"
    if rel.exists():
        d = json.loads(rel.read_text(encoding="utf-8"))
        notes.append(f"关系 {d.get('total')} 条：supported {d.get('supported')} / "
                     f"pending {d.get('pending')}；缺镜像 {d.get('missing_mirror')}；"
                     f"悬空 {d.get('dangling')}")
        if d.get("dangling"):
            fails.append(f"悬空边 {d['dangling']} 条")

    if a.semantic:
        code, out = run(["05-scripts/status.py", "--strict"])
        if code != 0:
            fails.append("--semantic：仍有未核准的支持关系（不许靠删陈述变绿）")

    if a.transcription:
        code, out = run(["05-scripts/verify_fullmd.py"])
        if code != 0:
            fails.append("--transcription：转写覆盖或收尾疑点未清")
        notes.append(out.strip().split("\n")[-1] if out.strip() else "转写检查：无输出")

    print("机械检查：")
    for n in notes:
        print("  ·", n)
    if fails:
        print("\n未通过：")
        for f in fails:
            print("  ✗", f)
        print("\n（机械通过 ≠ 内容成立。语义待核的部分见 status.py 与 semantic_review.py）")
        return 1
    print("\n机械通过。注意：这只说明格式与派生一致，不说明任何陈述成立。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
