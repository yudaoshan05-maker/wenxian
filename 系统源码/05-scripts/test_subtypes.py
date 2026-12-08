# -*- coding: utf-8 -*-
"""受控子类（手册 4.3）：人读表与机器事实源必须是同一张表。

1.3.0 的教训：`01-sub-types.md` 写"两者必须一致，validate.py 会比对"，
但 validate 当时只比了卡片与 yml，两文件其实各是一套命名。
所以这里直接断言两文件一致——这条测试就是那句承诺的执行体。
"""
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
RULES = ROOT / "01-rules"
UNITS = ROOT / "03-knowledge" / "units"
ID = re.compile(r"\A[a-z][a-z_]*\Z")


def yml_subtypes():
    d = yaml.safe_load((RULES / "type-rules.yml").read_text(encoding="utf-8"))
    return {t["id"]: [s["id"] for s in (t.get("sub_types") or [])] for t in d["types"]}


def md_subtypes():
    txt = (RULES / "01-sub-types.md").read_text(encoding="utf-8")
    sec = txt.split("## 15 类受控子类", 1)[1].split("## 已废除", 1)[0]
    out = {}
    for line in sec.split("\n"):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 2 or cells[0] == "类型" or set(cells[0]) <= {"-", " "}:
            continue
        ids = [m.group(1) for m in (re.match(r"([a-z_]+)", p.strip())
                                    for p in cells[1].split("／")) if m]
        if ids:
            out[cells[0]] = ids
    return out


class TestSubtypeTables(unittest.TestCase):
    def test_md_and_yml_same_types(self):
        self.assertEqual(set(md_subtypes()), set(yml_subtypes()))

    def test_md_and_yml_same_values(self):
        md, ym = md_subtypes(), yml_subtypes()
        diff = {t: (sorted(set(md.get(t, [])) - set(ym.get(t, []))),
                    sorted(set(ym.get(t, [])) - set(md.get(t, []))))
                for t in set(md) | set(ym)}
        diff = {k: v for k, v in diff.items() if v != ([], [])}
        self.assertEqual(diff, {}, f"两表不一致：{diff}")

    def test_no_duplicates_and_no_empty(self):
        for t, ids in yml_subtypes().items():
            self.assertEqual(ids, list(dict.fromkeys(ids)), f"{t} 有重复子类")
            self.assertTrue(ids, f"{t} 没有受控子类")

    def test_ids_are_snake_case(self):
        bad = [f"{t}.{i}" for t, ids in yml_subtypes().items() for i in ids if not ID.match(i)]
        self.assertEqual(bad, [], f"子类 id 不合规：{bad}")

    def test_cards_use_only_controlled_values(self):
        subs = yml_subtypes()
        bad = []
        for p in sorted(UNITS.rglob("*.md")):
            if p.name.startswith("_"):
                continue
            txt = p.read_text(encoding="utf-8")
            m = re.match(r"\A---\n(.*?)\n---\n", txt, re.S)
            fm = yaml.safe_load(m.group(1))
            st = fm.get("sub_type")
            if st and st not in subs.get(fm.get("type"), []):
                bad.append(f"{p.stem}:{fm.get('type')}.{st}")
        self.assertEqual(bad, [], f"{len(bad)} 张卡越界：{bad[:5]}")

    def test_sub_type_is_optional_but_documented(self):
        """规则 4.3 第 1 条：写不出受控值就留空。留空的卡必须能解释。"""
        empty = []
        for p in sorted(UNITS.rglob("*.md")):
            if p.name.startswith("_"):
                continue
            fm = yaml.safe_load(re.match(r"\A---\n(.*?)\n---\n",
                                         p.read_text(encoding="utf-8"), re.S).group(1))
            if not fm.get("sub_type"):
                empty.append(p.stem)
        pool = ROOT / "04-processing" / "pools" / "candidate-fields"
        note = "".join(f.read_text(encoding="utf-8") for f in pool.glob("*.md")) if pool.exists() else ""
        unexplained = [s for s in empty if s not in note]
        self.assertEqual(unexplained, [], f"留空但未进池：{unexplained}")


    def test_triage_uses_only_controlled_values(self):
        """1.3.5：1.3.1 的子类迁移只迁了卡，没迁台账。

        台账是准入记录——它越界时，引用该条目的地方无类可依，而 E018 只查 units/，
        所以这类残留在库里躺了一整天没人发现。E034 与这条测试是同一个抓手。
        """
        subs = yml_subtypes()
        bad = []
        for tp in sorted((ROOT / "04-processing" / "catalog").glob("*/triage.yml")):
            if tp.parent.name.startswith("_"):
                continue
            doc = yaml.safe_load(tp.read_text(encoding="utf-8")) or {}
            for it in doc.get("items") or []:
                t = (it.get("type") or "").strip()
                s = (it.get("sub_type") or "").strip()
                if t and t not in subs:
                    bad.append(f"{tp.parent.name} {it['id']}: type={t}")
                elif t and s and s not in subs[t]:
                    bad.append(f"{tp.parent.name} {it['id']}: {t}.{s}")
        self.assertEqual(bad, [], f"{len(bad)} 条台账越界：{bad[:5]}")

    def test_migration_table_has_no_leftover_in_triage(self):
        """迁移表里的废除值一个都不许留在台账里——留着就是没迁完。"""
        txt = (RULES / "01-sub-types.md").read_text(encoding="utf-8")
        sec = txt.split("## 已废除", 1)[1].split("## 存量卡片", 1)[0]
        abolished = set()
        for line in sec.split("\n"):
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            abolished |= {m for m in re.findall(r"`([a-z]+\.[a-z_]+)`", cells[0])}
        self.assertTrue(abolished, "迁移表没读到废除值，解析失效")
        leftover = []
        for tp in sorted((ROOT / "04-processing" / "catalog").glob("*/triage.yml")):
            if tp.parent.name.startswith("_"):
                continue
            doc = yaml.safe_load(tp.read_text(encoding="utf-8")) or {}
            for it in doc.get("items") or []:
                t = (it.get("type") or "").strip()
                s = (it.get("sub_type") or "").strip()
                if t and s and f"{t}.{s}" in abolished:
                    leftover.append(f"{tp.parent.name} {it['id']}: {t}.{s}")
        self.assertEqual(leftover, [], f"{len(leftover)} 条台账仍用废除值：{leftover[:5]}")


if __name__ == "__main__":
    unittest.main()
