# -*- coding: utf-8 -*-
"""派生重建（手册 8.4）：索引必须比卡新，结构门槛必须守住。

这一组测的不是"内容对不对"，是"改了卡有没有忘了重建"。
过期索引不会报错，只会让查询返回旧答案——比报错更难发现。
"""
import json
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "03-knowledge" / "units"
KB = ROOT / "03-knowledge"
STRUC = KB / "structure"
QUAR = ROOT / "04-processing" / "catalog" / "_quarantine.yml"


def mtime(p):
    return p.stat().st_mtime if p.exists() else -1


def newest_card():
    return max((mtime(p) for p in UNITS.rglob("*.md")), default=0)


def cards():
    for p in UNITS.rglob("*.md"):
        if p.name.startswith("_"):
            continue
        yield p, yaml.safe_load(p.read_text(encoding="utf-8").split("---")[1])


class TestDerivedArtifacts(unittest.TestCase):
    def test_unit_index_is_not_stale(self):
        idx = UNITS / "_index.json"
        self.assertTrue(idx.exists(), "缺 units/_index.json，先跑 index.py")
        self.assertGreaterEqual(mtime(idx), newest_card(), "索引比卡旧：跑 index.py")

    def test_relations_and_graph_are_not_stale(self):
        for name in ("relations.json", "graph.json"):
            p = KB / name
            self.assertTrue(p.exists(), f"缺 {name}，先跑 graph.py")
            self.assertGreaterEqual(mtime(p), newest_card(), f"{name} 比卡旧：跑 graph.py")

    def test_structure_index_has_five_layers(self):
        p = STRUC / "_index.json"
        self.assertTrue(p.exists(), "缺 structure/_index.json，先跑 structure_build.py")
        d = json.loads(p.read_text(encoding="utf-8"))
        for k in ("topics", "themes", "dimensions", "domains", "axes"):
            self.assertIn(k, d, f"结构索引缺层 {k}")

    def test_topics_require_twenty_new_ku(self):
        """手册 8.1：攒够 20 个新 KU 才触发发现。没到就先空着，不许硬造。"""
        quar = {c["slug"] for c in (yaml.safe_load(QUAR.read_text(encoding="utf-8")) or {}).get("cards", [])}
        main = [p for p, fm in cards() if p.stem not in quar]
        d = json.loads((STRUC / "_index.json").read_text(encoding="utf-8"))
        n_topics = (d.get("topics") or {}).get("count", 0)
        if len(main) < 20 and n_topics:
            self.fail(f"主库 {len(main)} 张（<20），却已有 {n_topics} 个 Topic")

    def test_quarantine_size_matches_index(self):
        quar = {c["slug"] for c in (yaml.safe_load(QUAR.read_text(encoding="utf-8")) or {}).get("cards", [])}
        idx = json.loads((UNITS / "_index.json").read_text(encoding="utf-8"))
        self.assertEqual(idx.get("quarantined"), len(quar),
                         "索引里的隔离计数与 _quarantine.yml 不符：跑 index.py")
        self.assertEqual(set(idx.get("quarantine_slugs") or []), quar)

    def test_card_status_is_only_active_or_superseded(self):
        bad = [p.stem for p, fm in cards() if fm.get("status") not in ("active", "superseded")]
        self.assertEqual(bad, [], f"状态非法：{bad[:5]}")


if __name__ == "__main__":
    unittest.main()
