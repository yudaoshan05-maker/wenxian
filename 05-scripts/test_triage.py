# -*- coding: utf-8 -*-
"""分类账（手册 619 行检查点 / 8.2）：每批都要有台账，且台账不许被脚本改写。

1.3.0 迁移后 ch01/ch02 两批台账消失，卡片照建——这就是"没有 admit 记录"的由来。
所以这里断言三件事：批次有台账、id 不复用、人工补录的条目重跑后仍在。
"""
import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "04-processing" / "catalog"
UNITS = ROOT / "03-knowledge" / "units"
STATUS_OK = {"hold", "build", "defer", "reject", "insufficient", "merge"}


def batches():
    return sorted(p for p in CATALOG.iterdir() if p.is_dir() and not p.name.startswith("_"))


def load(p):
    return yaml.safe_load((p / "triage.yml").read_text(encoding="utf-8"))


def norm(s):
    """名字归一：去括注、去书名号、去标点，只留主体字。用于无 card 字段的旧台账。"""
    s = re.sub(r"[（(].*?[）)]", "", str(s or ""))
    return re.sub(r"[《》〈〉\s·・、,，.。'\"“”‘’\-—–]", "", s)


def _debt():
    f = CATALOG / "_cardlink-debt.yml"
    if not f.exists():
        return {"debt": []}
    return yaml.safe_load(f.read_text(encoding="utf-8")) or {"debt": []}


DEBT = _debt()


class TestTriage(unittest.TestCase):
    def test_every_batch_has_triage(self):
        self.assertTrue(batches(), "catalog 下没有批次")
        missing = [p.name for p in batches() if not (p / "triage.yml").exists()]
        self.assertEqual(missing, [], f"批次缺台账：{missing}")

    def test_status_is_controlled(self):
        bad = []
        for p in batches():
            for it in load(p).get("items", []):
                if it.get("status") not in STATUS_OK:
                    bad.append(f"{p.name}/{it.get('surface')}={it.get('status')}")
        self.assertEqual(bad, [])

    def test_ids_unique_within_batch(self):
        for p in batches():
            ids = [it["id"] for it in load(p).get("items", [])]
            self.assertEqual(ids, list(dict.fromkeys(ids)), f"{p.name} id 重复")

    def test_reject_has_reason(self):
        bad = [f"{p.name}/{it['surface']}" for p in batches()
               for it in load(p).get("items", [])
               if it.get("status") == "reject" and not it.get("reason")]
        self.assertEqual(bad, [], "reject 必须写 reason，否则下次还会提同一条")

    def test_merge_has_target(self):
        bad = [f"{p.name}/{it['surface']}" for p in batches()
               for it in load(p).get("items", [])
               if it.get("status") == "merge" and not it.get("merged_into")]
        self.assertEqual(bad, [])

    def test_ledger_matches_triage(self):
        led = yaml.safe_load((CATALOG / "ledger.yml").read_text(encoding="utf-8"))
        seen = {b["workdir"]: b for b in led.get("batches") or []}
        for p in batches():
            doc = load(p)
            if p.name not in seen:
                self.fail(f"批次 {p.name} 未进 ledger.yml")
            self.assertEqual(seen[p.name]["total"], len(doc.get("items", [])),
                             f"{p.name} ledger total 与台账条数不符")

    def test_manual_entries_survive_rerun(self):
        """proposal=hold 但 status=build：脚本没抽到、人读到的对象。
        这类条目一旦被重跑抹掉，台账就不再是"唯一纽带"。"""
        manual = []
        for p in batches():
            for it in load(p).get("items", []):
                if it.get("proposal") == "hold" and it.get("status") == "build":
                    manual.append((p.name, it["surface"], it.get("reason", "")))
        self.assertTrue(manual, "没有任何人工补录条目——第一章复核后应至少有 8 条")
        bad = [f"{b}/{s}" for b, s, r in manual if "人工" not in r]
        self.assertEqual(bad, [], f"人工补录条目缺说明：{bad}")

    def test_build_items_point_to_a_card(self):
        """build 条目必须用 `card` 字段指明落到哪张卡。

        不能靠 surface 对齐：原文音译（克里斯蒂安斯泰恩森·托姆森）与卡标题（托姆森）
        本来就常不一致，靠名字对账会把"已建卡"报成"没建卡"。

        1.3.2 之前建的台账没有这个字段，记在 `_cardlink-debt.yml`。清单是棘轮：
        多一条报新断链，少一条报清单过期。
        """
        unlinked, bad = set(), []
        for p in batches():
            for it in load(p).get("items", []):
                if it.get("status") != "build":
                    continue
                slug = it.get("card")
                if not slug:
                    unlinked.add((p.name, it["surface"]))
                elif not list(UNITS.rglob(f"{slug}.md")):
                    bad.append(f"{p.name}/{it['surface']} card={slug} 无此卡")
        debt = {(b["batch"], b["surface"]) for b in DEBT.get("debt", [])}
        self.assertEqual(bad, [], f"card 指向不存在的卡：{bad}")
        new = sorted(unlinked - debt)
        stale = sorted(debt - unlinked)
        self.assertEqual(new, [], f"新增台账↔卡片断链：{new}")
        self.assertEqual(stale, [], f"断链清单过期，请删除这些行：{stale}")

    def test_build_entries_have_admission_or_debt(self):
        """手册 619 行：有卡必须有 admit 记录（四问逐条）。

        1.3.0 迁移前的台账没有 admission 列，36 条 build 只有结论没有理由，
        记在 `_admission-debt.yml`（棘轮，只许缩短）。第 2 章五卡试点（1.3.4）
        起，新建的 build 一律带四问。两种失效都要拦：
          · 有 build、无四问、也不在欠账清单 → 新增欠账
          · 四问已补、清单未删 → 棘轮过宽
        """
        p = CATALOG / "_admission-debt.yml"
        self.assertTrue(p.exists(), "缺 _admission-debt.yml")
        debt = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        owed = {(d["batch"], d["id"]) for d in debt.get("items", [])}
        keys = ("assertion", "endpoint", "distinction", "role_gate")
        bad, stale = [], []
        for b in batches():
            for it in load(b).get("items", []):
                if it.get("status") != "build":
                    continue
                ad = it.get("admission") or {}
                has = all(ad.get(k) for k in keys)
                key = (b.name, it["id"])
                if not has and key not in owed:
                    bad.append(f"{b.name}/{it['id']} {it['surface']}")
                if has and key in owed:
                    stale.append(f"{b.name}/{it['id']} {it['surface']}")
        self.assertEqual(bad, [], f"{len(bad)} 条 build 缺准入四问、也未记欠账：{bad[:6]}")
        self.assertEqual(stale, [], f"{len(stale)} 条四问已补但欠账清单未删（棘轮过宽）：{stale[:6]}")

    def test_every_card_of_chapter_is_in_batch(self):
        """反向：本章的卡必须在对应批次台账里有记录（build 条目）。

        少一条就是"建了卡但没有 admit 记录"——手册 619 行检查点失效。
        没有 `card` 的旧台账退化为名字比对（去括注、去书名号后比较）。
        """
        bad = []
        for p in batches():
            meta = load(p).get("meta") or {}
            m = re.search(r"ch(\d+)/", str(meta.get("source") or ""))
            if not m:
                continue
            chap = int(m.group(1))
            items = load(p).get("items", [])
            linked = {it.get("card") for it in items
                      if it.get("status") == "build" and it.get("card")}
            loose = {norm(it.get("surface")) for it in items if it.get("status") == "build"}
            for f in UNITS.rglob("*.md"):
                if f.name.startswith("_"):
                    continue
                fm = yaml.safe_load(re.match(r"\A---\n(.*?)\n---\n",
                                             f.read_text(encoding="utf-8"), re.S).group(1))
                cit = " ".join(s.get("citation", "") for s in fm.get("sources") or [])
                if not re.search(rf"第\s*{chap}\s*章", cit):
                    continue
                if f.stem in linked or norm(fm.get("title")) in loose:
                    continue
                bad.append(f"第{chap}章/{f.stem}（{p.name} 台账无记录）")
        self.assertEqual(bad, [], f"有卡无台账记录：{bad}")


if __name__ == "__main__":
    unittest.main()
