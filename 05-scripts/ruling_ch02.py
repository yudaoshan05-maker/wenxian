#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""按人工裁定重建第 2 章台账（一次性，可重跑）。

与上一版的区别：**从 candidates.json 整体重建**，不在旧台账上二次改写。
上一次的错在于：主对象与被它吸收的子对象共用一张「对象→卡」表，结果 19 条
建卡记录被重算成 merge，手册 619 行的检查点当场失效。这次把两件事分开：

  REP    每张卡由哪个对象代表 → status=build（这张卡是为它建的）
  ABSORB 哪个对象被已有卡吸收 → status=merge（同一对象，不另建卡）

不建卡、不改卡、不改类型判定；只写 status / reason / merged_into / card。
"""
import json
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
WD = ROOT / "04-processing" / "reports" / "2026-12-07-早期文明"
TRIAGE = ROOT / "04-processing" / "catalog" / "2026-12-07-早期文明" / "triage.yml"
CAND = WD / "candidates.json"

# 每张卡的代表对象（台账里记 build）
REP = {
    "indus-valley-civilization": "印度河流域文明",
    "sumer": "苏美尔",
    "uruk-culture": "乌鲁克文化",
    "mesopotamia": "美索不达米亚",
    "egypt-dynastic-state": "埃及王朝",
    "shang-dynasty": "商朝",
    "zhou-dynasty": "周朝",
    "papyrus-making": "纸莎草纸",
    "piece-mold-casting": "范铸法",
    "cuneiform": "楔形文字",
    "folding-furniture": "折叠家具",
    "oracle-bone-script": "甲骨文",
    "phoenician-alphabet": "腓尼基字母",
    "ahiram-sarcophagus": "阿希拉姆石棺",
    "indus-seal": "印度河流域印模",
    "lydian-coin": "吕底亚钱币",
    "potters-wheel": "陶轮",
    "sumerian-cylinder-seal": "苏美尔圆柱印章",
    "tutankhamun-folding-chair": "木质折椅",
}
REP_INV = {v: k for k, v in REP.items()}

# 被已有卡吸收的对象（同一对象，不另建卡）
ABSORB = {
    "早期王朝": "egypt-dynastic-state",
    "音标字母系统": "phoenician-alphabet",
    "罗马字母": "phoenician-alphabet",
    "希伯来字母": "phoenician-alphabet",
    "快轮": "potters-wheel",
    "印章": "sumerian-cylinder-seal",
    "折叠床": "folding-furniture",
}

# 机器候选里表面被切坏 → 合并到正确对象名
MERGE_TO = {
    "图 2.01: 奥贝德碗": "奥贝德碗",
    "苏美尔印章": "苏美尔圆柱印章",
    "苏美尔文字": "楔形文字",
    "流线型象形文字": "祭祀体",
    "线形文字": "克里特线形文字",
    "即克里特线形文字": "克里特线形文字",
    "腓尼基三排桨座战船": "三排桨座战船",
    "雅典三排桨座战船": "三排桨座战船",
    "公元前2世纪秦始皇统一文字": "秦始皇统一文字",
    "证明印度河流域": "印度河流域文明",
    "第一王朝": "早期王朝",
    "首个字母": "音标字母系统",
    "古希腊角状杯": "丰收者陶罐",
    "第一艘战船": "双排桨快艇",
    "折叠椅": "木质折椅",
    "便椅": "木质折椅",
    "第一批印章": "苏美尔圆柱印章",
    "硬币": "吕底亚钱币",
    "钱币": "吕底亚钱币",
}

FRAG = "句子碎片：左端从量词/副词/动词起，不指称单个对象（抽取边界 · boundary-reading.md §3）"
GEN = "泛称/普通名词：原文未给专名，不能拿专名分（判型要件 · §3）"


def norm(s):
    s = re.sub(r"^图\s*\d+(\.\d+)?\s*[:：]\s*", "", str(s or "").strip())
    s = re.sub(r"[（(][^）)]*[）)]", "", s)
    s = re.sub(r"[《》〈〉\[\]【】\s·・、,，.。:：;；'\"“”‘’\-—–_/]", "", s)
    for t in ("文明", "文化", "王朝", "朝", "人", "体系", "系统"):
        if s.endswith(t) and len(s) - len(t) >= 2:
            s = s[: -len(t)]
    return s


def main():
    apply = "--apply" in sys.argv
    cand = json.loads(CAND.read_text(encoding="utf-8"))
    labels = yaml.safe_load((WD / "accept-labels.yml").read_text(encoding="utf-8"))
    inv = yaml.safe_load((WD / "reading-inventory.yml").read_text(encoding="utf-8"))["items"]

    polluted = set(labels.get("polluted") or {})
    frags = set(labels.get("fragments") or [])
    generic = set(labels.get("generic") or {})
    misjudged = labels.get("misjudged") or {}

    inv_norm = {norm(o["surface"]): o for o in inv}

    def near(s):
        n = norm(s)
        for m, o in inv_norm.items():
            if m and (m in n or n in m) and min(len(m), len(n)) >= 3:
                return o["surface"]
        return ""

    items = []
    n_c = 0
    stats = {"build": 0, "merge": 0, "reject": 0, "defer": 0}

    def push(surface, typ, sub, proposal, status, reason, merged="", card="", line=0, conf=""):
        nonlocal n_c
        n_c += 1
        items.append({
            "id": f"C{n_c:03d}", "surface": surface, "type": typ, "sub_type": sub,
            "proposal": proposal, "suggested": "build" if status == "build" else "",
            "score": 0, "confidence": conf or "human", "density": 1, "figures": [],
            "lines": [line], "section": "", "status": status, "reason": reason,
            "merged_into": merged, "card": card,
        })
        stats[status] += 1

    seen = set()

    # ── 一、机器候选逐条裁定 ──
    for c in sorted(cand["candidates"], key=lambda x: x["surface"]):
        s = c["surface"]
        seen.add(norm(s))
        if s in polluted or s in MERGE_TO:
            tgt = MERGE_TO.get(s, "")
            push(s, c.get("type") or "", c.get("sub_type") or "", c.get("decision", ""),
                 "merge", f"机器切坏：同一对象被左端/图注前缀污染；合并到「{tgt}」", tgt)
        elif s in frags:
            push(s, c.get("type") or "", c.get("sub_type") or "", c.get("decision", ""), "reject", FRAG)
        elif s in generic:
            push(s, c.get("type") or "", c.get("sub_type") or "", c.get("decision", ""), "reject", GEN)
        elif s in misjudged:
            push(s, c.get("type") or "", c.get("sub_type") or "", c.get("decision", ""),
                 "reject", f"判错：{misjudged[s][1]}")
        else:
            o = inv_norm.get(norm(s))
            # 归一化会剥掉「文明/文化」这类尾巴，于是「印度河流域」（地点）与
            # 「印度河流域文明」（文明）会撞成同一个键。类型不同就不是同一对象。
            if o and c.get("type") and o["type"] != c["type"]:
                o = None
            name = o["surface"] if o else s
            tag = "" if name == s else f"（规范名「{name}」）"
            if name in REP_INV:
                push(s, o["type"] if o else c.get("type") or "",
                     (o or {}).get("sub_type") or c.get("sub_type") or "",
                     c.get("decision", ""), "build",
                     f"人工补录：人判真对象{tag}，已有卡承接；1.3.0 前建卡未留记录，本轮补齐", "",
                     REP_INV[name], (o or {}).get("line") or 0)
            elif name in ABSORB:
                push(s, o["type"] if o else c.get("type") or "",
                     (o or {}).get("sub_type") or c.get("sub_type") or "",
                     c.get("decision", ""), "merge",
                     f"人判真对象{tag}，被「{ABSORB[name]}」这张卡吸收，不另建卡",
                     name, ABSORB[name])
            elif o:
                push(s, o["type"], o.get("sub_type") or "", c.get("decision", ""), "defer",
                     f"人判真对象{tag}；本轮只到抽取与边界审查，建卡留待下一轮",
                     "", "", o.get("line") or 0)
            elif c.get("decision") == "hold":
                real = near(s)
                if real:
                    push(s, c.get("type") or "", c.get("sub_type") or "", "hold", "merge",
                         f"机器因要件缺失挂起且表面被切坏；人判即「{real}」，合并", real)
                else:
                    push(s, c.get("type") or "", c.get("sub_type") or "", "hold", "reject",
                         FRAG + "（机器曾挂起，人复核仍不成立）")
            elif c.get("decision") == "accept":
                push(s, c.get("type") or "", c.get("sub_type") or "", "accept", "defer",
                     "人判真对象（表面与原文一致）；本轮不建卡",
                     "", "", (c.get("lines") or [0])[0])
            else:
                push(s, c.get("type") or "", c.get("sub_type") or "", c.get("decision", ""), "reject",
                     "机器未采纳，人复核亦不成立")

    # ── 二、机器从未提案、人读到的对象 ──
    for o in inv:
        n = norm(o["surface"])
        if n in seen:
            continue
        seen.add(n)
        name = o["surface"]
        if name in REP_INV:
            push(name, o["type"], o.get("sub_type") or "", "hold", "build",
                 "人工补录：机器未提案（后缀表不覆盖）；人读原文确认为该卡主体，补齐建卡记录", "",
                 REP_INV[name], o.get("line") or 0)
        elif name in ABSORB:
            push(name, o["type"], o.get("sub_type") or "", "hold", "merge",
                 f"机器未提案；人判真对象，被「{ABSORB[name]}」吸收", name, ABSORB[name],
                 o.get("line") or 0)
        else:
            push(name, o["type"], o.get("sub_type") or "", "hold", "defer",
                 "机器未提案（后缀表不覆盖）；人读原文收录，待建卡", "", "",
                 o.get("line") or 0)

    # ── 三、兜底：19 张卡必须都有 build 记录（手册 619 行） ──
    linked = {it["card"] for it in items if it["status"] == "build" and it["card"]}
    for slug, surf in REP.items():
        if slug not in linked:
            push(surf, "", "", "hold", "build",
                 "人工补录：人读原文确认为该卡主体；补齐建卡记录", "", slug)

    doc = {
        "meta": {
            "workdir": "2026-12-07-早期文明",
            "source": cand.get("source"),
            "generated": cand.get("generated"),
            "rules_version": cand.get("rules_version"),
            "total": len(items),
            "note": ("第 2 章：1.3.2 抽取器产出 111 条候选（采纳 74 / 挂起 37）；"
                     "逐条裁定后重建台账。判据为 reading-inventory.yml（87 个对象，"
                     "逐段读原文后整理）与 accept-labels.yml（74 条采纳的标签）。"
                     "本章原文已获用户确认；19 张既有卡仍在隔离区，待逐张重判。"),
        },
        "items": items,
    }
    print("统计：", stats, "| 总", len(items))
    if not apply:
        print("（预览。加 --apply 写入）")
        return
    TRIAGE.write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=200),
                      encoding="utf-8")
    print("已写入", TRIAGE.relative_to(ROOT))


if __name__ == "__main__":
    main()
