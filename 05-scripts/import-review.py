#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""一次性迁移：把 review.md 里的人工复核结论写进 triage.yml。

为什么要这个脚本：triage.yml 是 2026-12-07 才引入的，而第 3 章的复核结论
是在它之前写成的散文（review.md）。散文机器读不回，台账可以。这里把 30 条
结论按候选名映射进去，让这批判断从此可被 --check 统计、可被下一次运行继承。

幂等：可重复运行。只写 status / reason / merged_into，不动机器字段。
迁移完成后本文件即可弃用；新批次应直接编辑 triage.yml。
"""

import sys
from collections import Counter
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import adapt  # noqa: E402

P = HERE / "triage.yml"

BUILD = ["罗马帝国", "哈尔斯塔特文化", "克里斯莫斯椅", "波特兰花瓶",
         "拉坦诺（La Tène）文化", "《力学纲要》", "菲隆"]

DEFER = ["希腊雅典赤陶基里克斯", "赫格索（Hegeso）石碑", "汽转球", "玻璃吹制",
         "安色尔字体", "拉丁字母", "方形大写字体", "简写大写字体", "古罗马方块大写字母",
         "庞贝（Pompeii）古城", "赫库兰尼姆古城"]

REJECT = {
    "陶土花瓶": "通名：原文指一类陶容器，不是一件器物",
    "者轻便座椅": "抽取片段：原文是「克里斯莫斯椅或者轻便座椅」的同位说明，左侧残留「者」",
    "圆形文字": "非独立术语：是安色尔字体的描述（「被称为安色尔字体的圆形文字」）",
    "左书写文字": "抽取片段：原文「从右到左书写文字」被切断，语义不成立",
    "书面文字": "通名：「用于书面文字的其他两种简略字体」",
    "简略字体": "集合名：「两种简略字体」，未给具体所指",
}

# 同一现实对象不得建两张卡：并入已有卡，不新建
MERGE = {"X型折叠椅": "folding-furniture", "紫罗兰双耳瓶": "portland-vase"}

INSUFFICIENT = {
    "《气体力学》": "作者冲突：L48 归希罗、L140 归菲隆，本章未裁定",
    "《折光仪》": "仅列名，无内容；旧版「图版」证据来自同段图 3.03，属误传",
    "《弹弩》": "仅列名，无内容",
    "《力学》": "仅列名，无内容；旧版「图版」证据来自同段图 3.03，属误传",
}

REASON = {
    "build": "人工复核：建卡",
    "defer": "人工复核：材料够，本轮不排期",
}


def main():
    doc = yaml.safe_load(P.read_text(encoding="utf-8"))
    items = doc["items"]
    by = {it["surface"]: it for it in items}

    def find(key):
        if key in by:
            return by[key]
        c = [it for it in items if key in it["surface"] or it["surface"] in key]
        return c[0] if len(c) == 1 else None

    missed = []
    for key in BUILD:
        it = find(key)
        if it:
            it["status"] = "build"
            it["reason"] = it.get("reason") or REASON["build"]
        else:
            missed.append(("build", key))
    for key in DEFER:
        it = find(key)
        if it:
            it["status"] = "defer"
            it["reason"] = it.get("reason") or REASON["defer"]
        else:
            missed.append(("defer", key))
    for key, why in REJECT.items():
        it = find(key)
        if it:
            it.update(status="reject", reason=why)
        else:
            missed.append(("reject：已被抽取闸门自行拦掉", key))
    for key, tgt in MERGE.items():
        it = find(key)
        if it:
            it.update(status="merge", merged_into=tgt, reason="与已有卡同一现实对象")
        else:
            missed.append(("merge：已被抽取闸门自行拦掉", key))
    for key, why in INSUFFICIENT.items():
        it = find(key)
        if it:
            it.update(status="insufficient", reason=why)
        else:
            missed.append(("insufficient", key))

    body = yaml.safe_dump(doc, allow_unicode=True, sort_keys=False,
                          default_flow_style=False, width=200)
    P.write_text(adapt.TRIAGE_HEADER + "\n" + body, encoding="utf-8")

    cnt = Counter(it["status"] for it in items)
    print("回填：", " / ".join(f"{k} {cnt.get(k, 0)}" for k in adapt.TRIAGE_STATUS))
    if missed:
        print("\n未落入台账的旧结论：")
        for st, k in missed:
            print(f"  [{st}] {k}")


if __name__ == "__main__":
    main()
