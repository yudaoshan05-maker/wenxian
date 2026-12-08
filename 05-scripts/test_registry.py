# -*- coding: utf-8 -*-
"""来源登记（手册 3.1 第 1 步 / 5.1）：来源可追，口径可复算。

两条硬规则在这里落地：
  1. 未登记的来源，其卡片不受理；
  2. bibliographic_only 只有书目，不得标为 source_backed 以上。
"""
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / "02-sources" / "registry.yml"
UNITS = ROOT / "03-knowledge" / "units"


def registry():
    return yaml.safe_load(REG.read_text(encoding="utf-8"))["sources"]


def chapter_metrics(path):
    """与 verify_fullmd.py 同口径：lines 不含末尾空行；chars 去空格换行。"""
    txt = path.read_text(encoding="utf-8")
    lines = len(txt.rstrip("\n").split("\n"))
    chars = len(re.sub(r"\s", "", txt))
    return lines, chars


class TestRegistry(unittest.TestCase):
    def setUp(self):
        self.reg = registry()

    def test_every_source_has_required_keys(self):
        bad = [k for k, v in self.reg.items()
               if not all(v.get(x) for x in ("kind", "work_id", "independence_group", "status"))]
        self.assertEqual(bad, [])

    def test_status_is_controlled(self):
        bad = [k for k, v in self.reg.items() if v["status"] not in ("ingested", "bibliographic_only")]
        self.assertEqual(bad, [])

    def test_ingested_sources_have_local_text(self):
        bad = []
        for k, v in self.reg.items():
            if v["status"] != "ingested":
                continue
            for ch in v.get("chapters") or []:
                p = ROOT / v["path"] / ch["file"] if v.get("path") else None
                if not p or not p.exists():
                    bad.append(f"{k}/{ch['id']}")
        self.assertEqual(bad, [], f"已登记为 ingested 但正文不在本机：{bad}")

    def test_chapter_lines_and_chars_match_file(self):
        bad = []
        for k, v in self.reg.items():
            if v["status"] != "ingested":
                continue
            for ch in v.get("chapters") or []:
                p = ROOT / v["path"] / ch["file"]
                n, c = chapter_metrics(p)
                if n != ch.get("lines") or c != ch.get("chars"):
                    bad.append(f"{k}/{ch['id']}: 登记 {ch.get('lines')}/{ch.get('chars')}，实测 {n}/{c}")
        self.assertEqual(bad, [], "口径不一致：" + "; ".join(bad))

    def test_every_card_doc_id_is_registered(self):
        bad = []
        for p in sorted(UNITS.rglob("*.md")):
            if p.name.startswith("_"):
                continue
            fm = yaml.safe_load(re.match(r"\A---\n(.*?)\n---\n",
                                        p.read_text(encoding="utf-8"), re.S).group(1))
            for s in fm.get("sources") or []:
                if s.get("doc_id") not in self.reg:
                    bad.append(f"{p.stem}:{s.get('doc_id')}")
        self.assertEqual(bad, [], f"{len(bad)} 条引用未登记来源")

    def test_bibliographic_only_cards_are_not_overclaimed(self):
        """只有书目的来源，不得产出 source_backed 以上。"""
        biblio = {k for k, v in self.reg.items() if v["status"] == "bibliographic_only"}
        bad = []
        for p in sorted(UNITS.rglob("*.md")):
            if p.name.startswith("_"):
                continue
            fm = yaml.safe_load(re.match(r"\A---\n(.*?)\n---\n",
                                        p.read_text(encoding="utf-8"), re.S).group(1))
            ids = {s.get("doc_id") for s in fm.get("sources") or []}
            if ids and ids <= biblio and fm.get("evidence_status") in (
                    "source_backed", "partially_verified", "externally_verified"):
                bad.append(f"{p.stem}:{fm.get('evidence_status')}")
        self.assertEqual(bad, [], f"书目级卡被标高：{bad}")


class TestSourceMismatch(unittest.TestCase):
    """E033 的抓手：citation 与 doc_id 来源零重合。这是 1.3.1 抓出 16 条错配后补的。"""

    def setUp(self):
        import validate
        self.overlap = validate.overlap

    def test_catches_wrong_book(self):
        self.assertFalse(self.overlap(
            'Wikipedia contributors. "Florence Nightingale." Wikipedia.',
            "世界设计史（中译本，第 I 卷）", "马格林（Victor Margolin）"))

    def test_accepts_right_book(self):
        self.assertTrue(self.overlap(
            "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 1 章〈史前时代〉.",
            "世界设计史（中译本，第 I 卷）", "马格林（Victor Margolin）"))

    def test_accepts_web_title(self):
        self.assertTrue(self.overlap(
            'Wikipedia contributors. "Wood engraving." Wikipedia.',
            "Wood engraving", "Wikipedia contributors"))

    def test_is_not_fooled_by_common_suffix(self):
        self.assertFalse(self.overlap("某出版社. 另一本书.", "世界设计史", "马格林"))


if __name__ == "__main__":
    unittest.main()
