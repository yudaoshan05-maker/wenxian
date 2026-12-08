# -*- coding: utf-8 -*-
"""建卡前的 slug / id 冲突检查。"""
import glob
import importlib.util
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = ["_ch05_re_w1", "_ch05_re_w2", "_ch05_re_w3", "_ch05_re_w4"]


def main():
    have = {os.path.basename(p).replace(".md", ""): os.path.basename(os.path.dirname(p))
            for p in glob.glob(str(ROOT / "03-knowledge/units/*/*.md"))}
    new = []
    for f in FILES:
        spec = importlib.util.spec_from_file_location("d", ROOT / "05-scripts" / f"{f}.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for it in mod.ITEMS:
            new.append((it["id"], it["slug"], it["type"], len(it["evidence"])))
    print("new cards:", len(new))
    clash = [(i, s, t, have[s]) for i, s, t, _ in new if s in have]
    print("slug 撞名:", len(clash))
    for c in clash:
        print("   ", c)
    ids = [i for i, _, _, _ in new]
    print("id 重复:", len(ids) - len(set(ids)), "id 范围:", min(ids), max(ids))
    print("证据总行:", sum(n for *_, n in new))
    thin = [(i, s, n) for i, s, t, n in new if n < 2]
    print("证据 <2 的卡:", thin)


if __name__ == "__main__":
    main()
