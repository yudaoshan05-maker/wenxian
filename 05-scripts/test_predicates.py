# -*- coding: utf-8 -*-
"""谓词（手册 7.1）：44 条正向、正反成对、domain/range 合法。

关系方向错了不会报错，只会悄悄错。所以这里把"表内自洽"与"卡上每条边合法"
分开断言：前者测表，后者测数据。
"""
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
RULES = ROOT / "01-rules"
UNITS = ROOT / "03-knowledge" / "units"


def load():
    preds = yaml.safe_load((RULES / "predicates.yml").read_text(encoding="utf-8"))
    domain = yaml.safe_load((RULES / "domain.yml").read_text(encoding="utf-8"))
    legal, dom_range = {}, {}
    for g in preds["groups"]:
        for t in g["types"]:
            legal[t["id"]] = t
            legal[t["inverse"]] = t
            dom_range[t["id"]] = (t["domain"], t["range"])
            dom_range[t["inverse"]] = (t["range"], t["domain"])
    return preds, set(domain["enums"]["type"]), legal, dom_range


class TestPredicateTable(unittest.TestCase):
    def setUp(self):
        self.preds, self.types, self.legal, self.dom_range = load()

    def test_forward_predicate_count_is_44(self):
        n = sum(len(g["types"]) for g in self.preds["groups"])
        self.assertEqual(n, 44, f"正向谓词 {n} 条，手册 7.1 为 44")

    def test_every_predicate_has_inverse(self):
        """谓词表只列正向；反向靠 inverse 字段隐含，不单独成条。
        contemporary_with / same_as 是对称谓词，自反合法，但必须显式在册。"""
        SYMMETRIC = {"contemporary_with", "same_as"}
        bad = [t["id"] for g in self.preds["groups"] for t in g["types"]
               if not t.get("inverse") or (t["inverse"] == t["id"] and t["id"] not in SYMMETRIC)]
        self.assertEqual(bad, [], f"缺反向：{bad}")

    def test_inverse_is_unique(self):
        """一个反向只对应一个正向，否则图上反向边不知道该归一成谁。"""
        inv = [t["inverse"] for g in self.preds["groups"] for t in g["types"]]
        dup = {i for i in inv if inv.count(i) > 1}
        self.assertEqual(sorted(dup), [], f"多个正向共用一个反向：{sorted(dup)}")

    def test_domain_and_range_are_15_types(self):
        bad = []
        for g in self.preds["groups"]:
            for t in g["types"]:
                for ty in t["domain"] + t["range"]:
                    if ty not in self.types:
                        bad.append(f"{t['id']}:{ty}")
        self.assertEqual(bad, [], f"domain/range 越界：{bad}")

    def test_no_duplicate_forward_ids(self):
        ids = [t["id"] for g in self.preds["groups"] for t in g["types"]]
        dup = {i for i in ids if ids.count(i) > 1}
        self.assertEqual(sorted(dup), [])


class TestRelationsOnCards(unittest.TestCase):
    """卡上的边必须过同一个表。借 validate 的解析口径，避免两套实现。"""

    def setUp(self):
        self.preds, self.types, self.legal, self.dom_range = load()
        self.dirs = yaml.safe_load((RULES / "domain.yml").read_text(encoding="utf-8"))["type_dirs"]

    def test_every_relation_line_uses_legal_predicate(self):
        bad = []
        for p in sorted(UNITS.rglob("*.md")):
            if p.name.startswith("_"):
                continue
            body = p.read_text(encoding="utf-8")
            for line in body.split("\n"):
                m = re.match(r"^-\s+(.+?)（([a-z_]+)）：\[", line.strip())
                if m and m.group(2) not in self.legal:
                    bad.append(f"{p.stem}:{m.group(2)}")
        self.assertEqual(bad, [], f"{len(bad)} 条边用未受控谓词")

    def test_relation_targets_exist(self):
        bad = []
        for p in sorted(UNITS.rglob("*.md")):
            if p.name.startswith("_"):
                continue
            for line in p.read_text(encoding="utf-8").split("\n"):
                m = re.match(r"^-\s+(.+?)（([a-z_]+)）：\[([^\]]+)\]\(([^)]+)\)", line.strip())
                if not m:
                    continue
                tgt = (ROOT / "03-knowledge" / "units" / Path(m.group(4)).parent.name
                       / Path(m.group(4)).name)
                if not tgt.exists():
                    bad.append(f"{p.stem}→{m.group(4)}")
        self.assertEqual(bad, [], f"{len(bad)} 条悬空边")


class TestReflexivePredicate(unittest.TestCase):
    """自反谓词的 id 与 inverse 同名。

    `graph.load_preds()` 若照常写 `canon[inverse] = (t, True)`，同名项会把
    `canon[id]` 覆盖成"方向反转"版：两端各写一次也合不成一条边，
    实测报「缺镜像 2」。第 2 章试点建出第一个 contemporary_with 实例才暴露。
    """

    def test_self_inverse_does_not_flip_direction(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "graphmod", ROOT / "05-scripts" / "graph.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        canon, _ = mod.load_preds()
        preds, _, _, _ = load()
        reflexive = [t for g in preds["groups"] for t in g["types"]
                     if t["inverse"] == t["id"]]
        self.assertTrue(reflexive, "谓词表里没有自反谓词？contemporary_with 应是")
        for t in reflexive:
            _, flipped = canon[t["id"]]
            self.assertFalse(flipped, f"{t['id']} 被当成反向谓词，边方向会整体反转")

    def test_symmetric_predicate_normalizes_both_endpoints(self):
        """对称谓词两端各写一次，必须落到同一条边（否则报「缺镜像」）。"""
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "graphmod", ROOT / "05-scripts" / "graph.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        canon, _ = mod.load_preds()
        preds, _, _, _ = load()
        t = next(t for g in preds["groups"] for t in g["types"]
                 if t["inverse"] == t["id"])
        a, b = "units/works/a", "units/works/b"
        self.assertEqual(mod.orient(a, b, t, False), mod.orient(b, a, t, False),
                         f"{t['id']} 两端写法未归一，会生成两条反向边")


if __name__ == "__main__":
    unittest.main()
