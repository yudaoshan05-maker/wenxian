#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""1.3.1 一次性迁移：子类表归一（规则书 vs 机器事实源 vs 卡片）。

背景（2026-12-07 第一章端到端复核发现）：
  `01-rules/01-sub-types.md` 自称"机器事实源是 type-rules.yml 的 sub_types，
  两者必须一致，validate.py 会比对（E018）"。实测三处不一致：
    1. 两文件是两套命名（archaeological vs archaeological_culture / lithic_industry）；
    2. type-rules.yml 的 procedure 段有重复条目（woodworking / writing_material / printing 各两次）；
    3. 15 类里 6 类缺 md 列出的子类，另有 md 未列出的值（diagram / artifact_type / object_class）。

本脚本以 `01-sub-types.md` 为准（它是人读规则书，命名更系统，且手册 4.3 指向它），
重建 type-rules.yml 的 sub_types，并归一卡片上的 sub_type。

迁移映射（卡片）：
  culture.lithic_industry        → culture.archaeological   （有命名遗址与器物组合）
  culture.archaeological_culture → culture.archaeological   （纯改名）
  procedure.lithic               → 留空（8 个受控值里无石器打制，进 candidate-fields）
  term.object_class              → 留空（受控表无器物类别，进 candidate-fields）
  work.diagram                   → 留空（受控表无图版，进 candidate-fields）
  term.classification_system     → term.classification      （同义改名）

规则 4.3 第 1 条：写不出受控值 → 留空，不要造。所以留空是合规处置，不是漏改。

用法：
  python 05-scripts/migrate_subtypes_1_3_1.py --dry-run
  python 05-scripts/migrate_subtypes_1_3_1.py --apply
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "01-rules" / "type-rules.yml"
UNITS = ROOT / "03-knowledge" / "units"
POOL = ROOT / "04-processing" / "pools" / "candidate-fields"

# 以 01-sub-types.md 为准（顺序即判定顺序：更具体的在前）
NEW_SUBTYPES = {
    "person": [
        ("inventor", r"(发明)"),
        ("engineer", r"(工程师|技师)"),
        ("architect", r"(建筑师|设计者)"),
        ("artist", r"(艺术家|画家|雕刻家|雕塑家)"),
        ("ruler", r"(国王|法老|皇帝|大帝|执政官|君主|苏丹|哈里发)"),
        ("scholar", r"(学者|考古学家|数学家|医生|作家|哲学家|理论家|编辑|制图师)"),
        ("craftsman", r"(匠|工匠|石匠|陶工|抄写员|印刷商)"),
        ("merchant", r"(商人|商贾|行商)"),
        ("reformer", r"(改革者|改革家|护士|传教士)"),
    ],
    "family": [
        ("dynasty", r"(王朝|王室|皇族)"),
        ("clan", r"(氏族|宗族)"),
        ("house", r"(家族|商号)"),
    ],
    "institution": [
        ("workshop", r"(工坊|作坊|工厂)"),
        ("guild", r"(行会|公会)"),
        ("monastery", r"(修道院|寺院)"),
        ("school", r"(学校|学堂)"),
        ("academy", r"(学院|学园|书院)"),
        ("museum", r"(博物馆)"),
        ("library", r"(图书馆|档案馆)"),
        ("publisher", r"(出版社|出版机构|书局)"),
        ("firm", r"(商号|公司|商行)"),
        ("foundation", r"(基金会)"),
    ],
    "polity": [
        ("empire", r"(帝国)"),
        ("kingdom", r"(王国)"),
        ("dynasty_state", r"(王朝国家|王朝)"),
        ("city_state", r"(城邦)"),
        ("republic", r"(共和国)"),
        ("chiefdom", r"(酋邦)"),
    ],
    "civilization": [
        ("river_valley", r"(河流域|河谷文明)"),
        ("classical", r"(古典文明)"),
        ("medieval", r"(中世纪文明)"),
    ],
    "culture": [
        ("archaeological", r"(文化|文明|遗址群)"),
        ("artistic", r"(艺术风格|风格|流派)"),
        ("technological", r"(技术传统|石器|旧石器|工业)"),
        ("religious", r"(宗教文化|信仰)"),
    ],
    "place": [
        ("site", r"(遗址|城址|废墟)"),
        ("settlement", r"(聚落|村落|定居点)"),
        ("city", r"(城市|古城)"),
        ("region", r"(地区|平原|流域|半岛|行省|境内)"),
        ("waterway", r"(水道|运河|河|海峡)"),
        ("route", r"(路线|商路|道路)"),
    ],
    "building": [
        ("temple", r"(神庙|神殿)"),
        ("palace", r"(宫殿)"),
        ("tomb", r"(陵墓|墓葬|王陵)"),
        ("fortification", r"(城防|城墙|要塞)"),
        ("bath", r"(浴场)"),
        ("church", r"(教堂)"),
        ("mosque", r"(清真寺)"),
        ("house", r"(住宅|民居)"),
        ("workshop_building", r"(工场建筑|作坊建筑)"),
        ("infrastructure", r"(基础设施|桥|渠)"),
    ],
    "work": [
        ("vessel", r"(容器|瓶|杯|碗|壶|罐|炊具)"),
        ("furniture", r"(家具|椅|桌|床)"),
        ("sculpture", r"(雕塑|雕像|石棺)"),
        ("armor", r"(甲胄|头盔|盾)"),
        ("weapon", r"(武器|弓|剑|匕首)"),
        ("tool", r"(工具|手斧|石器)"),
        ("machine", r"(机械|器械|装置|水磨)"),
        ("coin", r"(钱币|硬币|金币|银币)"),
        ("seal", r"(印章|印模)"),
        ("textile", r"(织物|纺织品|布|毯)"),
        ("manuscript_object", r"(写本实物|经卷)"),
        ("model", r"(模型)"),
    ],
    "publication": [
        ("monograph", r"(专著|论著|一书)"),
        ("edited_volume", r"(文集|汇编)"),
        ("periodical", r"(期刊|杂志|报刊)"),
        ("manuscript", r"(抄本|手稿)"),
        ("atlas", r"(图集|地图集|图册)"),
        ("translation", r"(译本|译注)"),
    ],
    "archive": [
        ("contract", r"(契约|合同)"),
        ("ledger", r"(账簿|账册)"),
        ("letter", r"(信件|书信)"),
        ("inscription", r"(铭文|碑文)"),
        ("charter", r"(特许状)"),
        ("register", r"(登记册|名册)"),
    ],
    "term": [
        ("writing_system", r"(字母表|字母|文字|文字系统)"),
        ("script", r"(字体|书体)"),
        ("classification", r"(分类|体系|分期|时代|三时代)"),
        ("style_term", r"(风格|样式|式样)"),
        ("technique_term", r"(技法|工艺|手法)"),
        ("measure", r"(尺|寸|单位|标准量)"),
    ],
    "concept": [
        ("periodization", r"(分期|时代|三时代)"),
        ("style_concept", r"(风格|样式|哥特式|古典式)"),
        ("theory", r"(理论|学说)"),
        ("ideology", r"(主义|意识形态)"),
        ("doctrine", r"(教义|信条)"),
    ],
    "event": [
        ("war", r"(战争|战役)"),
        ("conquest", r"(征服)"),
        ("migration", r"(迁徙|移民)"),
        ("reform", r"(改革|改良)"),
        ("disaster", r"(灾害|瘟疫|饥荒)"),
        ("founding", r"(建立|创立|建国)"),
        ("council", r"(会议|公会议|议事会)"),
    ],
    "procedure": [
        ("metalworking", r"(金属|铸造|锻造|焊接)"),
        ("glassmaking", r"(玻璃|吹制)"),
        ("ceramic", r"(陶|瓷|烧制)"),
        ("woodworking", r"(木工|木作)"),
        ("textile_production", r"(纺织|编织)"),
        ("writing_material", r"(书写材料|纸|墨|笔)"),
        ("printing", r"(印刷|雕版|活字)"),
        ("construction", r"(建造|营造|建筑技术)"),
    ],
}

# 卡片上的旧值 → 新值；None 表示留空（受控表无对应，进池）
CARD_MAP = {
    "archaeological_culture": "archaeological",
    "lithic_industry": "archaeological",
    "classification_system": "classification",
    "style": "style_term",
    "artifact_type": None,
    "object_class": None,
    "diagram": None,
    "lithic": None,
    "metal_casting": "metalworking",
    "glassblowing": "glassmaking",
    "ceramic_forming": "ceramic",
}

POOL_ENTRIES = [
    ("procedure", "lithic", "石器打制技术（勒瓦卢瓦等）", "procedure 受控表 8 个子类均为材料工艺，无石器打制", "levallois-technique"),
    ("term", "object_class", "器物类别术语（复合工具、折叠家具、统计图集）", "term 受控表 6 个子类无器物类别", "composite-tool / folding-furniture / statistical-atlas"),
    ("work", "diagram", "图版/图示（死亡原因图等）", "work 受控表 12 个子类无图版", "nightingale-mortality-diagram"),
]


def render_block(tid):
    lines = ["  sub_types:"]
    for sid, pat in NEW_SUBTYPES[tid]:
        lines.append(f"  - id: {sid}")
        lines.append(f"    pattern: {pat}")
    return "\n".join(lines) + "\n"


def rebuild_rules(text, apply):
    """按类型段替换 sub_types 块。"""
    changed = []
    for tid in NEW_SUBTYPES:
        # 定位该类型段：- id: <tid> 起，到下一个顶层 - id: 或文件尾
        m = re.search(rf"^- id: {re.escape(tid)}\n", text, re.M)
        if not m:
            changed.append((tid, "段未找到"))
            continue
        start = m.end()
        nxt = re.search(r"^- id: ", text[start:], re.M)
        end = start + nxt.start() if nxt else len(text)
        seg = text[start:end]
        new_seg, n = re.subn(r"^  sub_types:\n(?:  - id: .*\n    pattern: .*\n)+", render_block(tid), seg, flags=re.M)
        if n != 1:
            changed.append((tid, f"sub_types 块替换 {n} 次，未处理"))
            continue
        text = text[:start] + new_seg + text[end:]
        changed.append((tid, "ok"))
    # 去掉重复的 version / updated 行（YAML 重复键）
    text = re.sub(r"^version: .*\nupdated: .*\nversion: .*\nupdated: .*\n", "version: 1.3.1\nupdated: 2026-12-07\n", text, count=1, flags=re.M)
    return text, changed


def migrate_cards(apply):
    out = []
    for p in sorted(UNITS.rglob("*.md")):
        txt = p.read_text(encoding="utf-8")
        m = re.search(r"^---\n(.*?)\n---\n", txt, re.S)
        if not m:
            continue
        fm = yaml.safe_load(m.group(1))
        old = fm.get("sub_type")
        if not old or old not in CARD_MAP:
            continue
        new = CARD_MAP[old]
        body = m.group(1)
        if new is None:
            body2 = re.sub(r"^sub_type: .*\n", "", body, count=1, flags=re.M)
            note = f"{old} → 留空（进 pools/candidate-fields）"
        else:
            body2 = re.sub(rf"^sub_type: {re.escape(old)}$", f"sub_type: {new}", body, count=1, flags=re.M)
            note = f"{old} → {new}"
        new_txt = "---\n" + body2 + "\n---\n" + txt[m.end():]
        out.append((p.stem, note))
        if apply:
            p.write_text(new_txt, encoding="utf-8")
    return out


def write_pools(apply):
    POOL.mkdir(parents=True, exist_ok=True)
    for tid, sid, desc, why, objs in POOL_ENTRIES:
        f = POOL / f"{tid}.{sid}.md"
        if f.exists():
            continue
        if apply:
            f.write_text(
                f"""# 子类缺口：{tid}.{sid}

- 受控表位置：`01-rules/01-sub-types.md` → {tid}
- 需求：{desc}
- 为什么不转正：{why}
- 现有对象（{len(objs.split(' / '))} 个，门槛 ≥5）：{objs}
- 状态：候选。攒够 5 个同类才提交转正（手册 8.5）；达标前卡片 `sub_type` 留空。

> 由 `migrate_subtypes_1_3_1.py` 于 2026-12-07 建立。不删除、可复活。
""",
                encoding="utf-8",
            )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    if not a.dry_run and not a.apply:
        sys.exit("要么 --dry-run，要么 --apply")

    text = RULES.read_text(encoding="utf-8")
    new_text, changed = rebuild_rules(text, a.apply)
    print("== sub_types 重建 ==")
    for tid, st in changed:
        print(f"  {tid:14} {st}")
    print("\n== 卡片归一 ==")
    cards = migrate_cards(a.apply)
    for s, note in cards:
        print(f"  {s:32} {note}")
    print(f"  共 {len(cards)} 张")
    print("\n== 候选池 ==")
    for tid, sid, *_ in POOL_ENTRIES:
        print(f"  candidate-fields/{tid}.{sid}.md")

    if a.apply:
        RULES.write_text(new_text, encoding="utf-8")
        write_pools(True)
        print("\n已写入。下一步：validate.py → status.py → index/graph/structure")
    else:
        print("\n（dry-run，未写盘）")


if __name__ == "__main__":
    main()
