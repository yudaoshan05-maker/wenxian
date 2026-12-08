# -*- coding: utf-8 -*-
"""状态派生（手册 6.4 / P5）。

断言的是派生规则本身，不是某张卡的值：
  逐陈述 claim → 证据 → 字段状态 → 整卡取最低
没有判读 = 支持待核 = unverified。这是设计，不是故障。
"""
import unittest

import status


ROW = {"id": "evd-x-001", "ku": "x", "field": "period", "source": "s",
       "span": "ch01 L12", "quote": "q", "scope": "basic_fact", "group": "g1"}


def rev(ok=True, stance="supports"):
    return {"reviewed": True, "support_review": "confirmed" if ok else "rejected",
            "stance": stance}


class TestDerive(unittest.TestCase):
    def test_no_rows_is_unverified(self):
        st, conf, why = status.derive([], {})
        self.assertEqual((st, conf), ("unverified", "low"))

    def test_rows_without_review_is_unverified(self):
        st, conf, _ = status.derive([ROW], {})
        self.assertEqual(st, "unverified")

    def test_all_confirmed_single_group_is_source_backed(self):
        st, conf, why = status.derive([ROW], {ROW["id"]: rev()})
        self.assertEqual((st, conf), ("source_backed", "medium"))
        self.assertEqual(why["groups"], 1)

    def test_two_independent_groups_is_partially_verified(self):
        r2 = dict(ROW, id="evd-x-002", group="g2")
        st, conf, _ = status.derive([ROW, r2], {ROW["id"]: rev(), r2["id"]: rev()})
        self.assertEqual((st, conf), ("partially_verified", "high"))

    def test_one_pending_row_caps_at_unverified(self):
        r2 = dict(ROW, id="evd-x-002")
        st, conf, why = status.derive([ROW, r2], {ROW["id"]: rev()})
        self.assertEqual(st, "unverified")
        self.assertEqual(why["pending"], 1)

    def test_rejected_support_does_not_count(self):
        st, _, _ = status.derive([ROW], {ROW["id"]: rev(ok=False)})
        self.assertEqual(st, "unverified")

    def test_dissent_stance_does_not_count(self):
        st, _, _ = status.derive([ROW], {ROW["id"]: rev(stance="contradicts")})
        self.assertEqual(st, "unverified")


class TestAbsentFields(unittest.TestCase):
    def test_source_silence_is_not_missing_evidence(self):
        body = "**period**：本章未给独立年代。\n**name**：奥杜韦。"
        flds, absent = status.body_fields(body, with_absent=True)
        self.assertEqual(flds, {"period", "name"})
        self.assertEqual(absent, {"period"})

    def test_unknown_wording_is_not_treated_as_absent(self):
        body = "**period**：约 170 万年前。"
        _, absent = status.body_fields(body, with_absent=True)
        self.assertEqual(absent, set())


if __name__ == "__main__":
    unittest.main()
