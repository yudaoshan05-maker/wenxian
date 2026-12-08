# -*- coding: utf-8 -*-
"""证据表（手册 6.1）：9 列、id 格式、source_span 格式。

断言针对全库数据，因为这几条是硬规则：列数错了、span 写错了，
后续所有派生都会跟着错，且不会自己暴露。
"""
import re
import unittest
from pathlib import Path

import yaml

import status

ROOT = Path(__file__).resolve().parents[1]
EVID = ROOT / "03-knowledge" / "evidence"
UNITS = ROOT / "03-knowledge" / "units"

COLUMNS = ["evidence_id", "ku_id", "field", "source_id", "source_span",
           "original_quote", "claim_scope", "independence_group", "support_review"]
SPAN = re.compile(r"ch\d\d( L\d+(–L\d+)?)?\Z")


def all_rows():
    for f in sorted(EVID.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        for line in f.read_text(encoding="utf-8").split("\n"):
            if line.startswith("| evd-"):
                yield f, line


class TestEvidenceTable(unittest.TestCase):
    def test_header_has_nine_columns(self):
        f = next((x for x in EVID.rglob("*/*.md") if not x.name.startswith("_")), None)
        self.assertIsNotNone(f, "没有证据文件")
        head = [l for l in f.read_text(encoding="utf-8").split("\n") if l.startswith("| evidence_id")]
        self.assertTrue(head, "证据表缺表头")
        cols = [c.strip() for c in head[0].strip("|").split("|")]
        self.assertEqual(len(cols), 9, f"证据表头 {len(cols)} 列")
        self.assertEqual(cols[0], "evidence_id")

    def test_every_row_has_nine_cells(self):
        bad = [f"{f.name}: {line[:50]}" for f, line in all_rows()
               if len([x for x in line.strip("|").split("|")]) != 9]
        self.assertEqual(bad, [], f"{len(bad)} 行不是 9 列")

    def test_evidence_id_is_stable_format(self):
        bad = [line.split("|")[1].strip() for _, line in all_rows()
               if not re.fullmatch(r"evd-[a-z0-9-]+-\d{3}", line.split("|")[1].strip())]
        self.assertEqual(bad[:5], [], f"{len(bad)} 个 evidence_id 格式不对")

    def test_source_span_format(self):
        bad = [line.split("|")[5].strip() for _, line in all_rows()
               if not SPAN.match(line.split("|")[5].strip())]
        self.assertEqual(bad[:5], [], f"{len(bad)} 个 source_span 格式不对")

    def test_original_quote_not_empty(self):
        bad = [line.split("|")[1].strip() for _, line in all_rows()
               if line.split("|")[6].strip() in ("", "—", "-")]
        self.assertEqual(bad[:5], [], f"{len(bad)} 行引文为空")

    def test_ku_id_points_to_real_card(self):
        """规则 05-evidence-record：ku_id 是 `units/<类型目录>/<slug>`（不带 .md）。"""
        bad = [line.split("|")[2].strip() for _, line in all_rows()
               if not (ROOT / "03-knowledge" / (line.split("|")[2].strip() + ".md")).exists()]
        self.assertEqual(bad[:5], [], f"{len(bad)} 行指向不存在的卡")

    def test_ku_id_uses_path_form(self):
        bad = [line.split("|")[2].strip() for _, line in all_rows()
               if not line.split("|")[2].strip().startswith("units/")]
        self.assertEqual(bad[:5], [], f"{len(bad)} 行 ku_id 不是 units/<dir>/<slug> 形式")

    def test_evidence_ids_are_unique(self):
        ids = [line.split("|")[1].strip() for _, line in all_rows()]
        dup = {i for i in ids if ids.count(i) > 1}
        self.assertEqual(sorted(dup)[:5], [], f"{len(dup)} 个 id 重复")


class TestEvidenceParse(unittest.TestCase):
    def test_parser_keeps_eight_fields(self):
        from tempfile import NamedTemporaryFile
        row = ("| evd-x-001 | x | period | s | ch01 L12 | 引文 | basic_fact | g1 | reviewed |\n")
        with NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as fh:
            fh.write(row)
            p = Path(fh.name)
        try:
            got = status.evidence_rows(p)
        finally:
            p.unlink(missing_ok=True)
        self.assertEqual(len(got), 1)
        self.assertEqual(got[0]["field"], "period")
        self.assertEqual(got[0]["span"], "ch01 L12")


if __name__ == "__main__":
    unittest.main()
