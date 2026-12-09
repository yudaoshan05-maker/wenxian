# -*- coding: utf-8 -*-
"""把 ch26—ch37 自动抽取废稿中尚未人工返工的部分补回主库。

补回范围：
- ch33：仅 L364 之后（旅游图形、欧洲广告中的非洲人形象），避免覆盖已精读的 L7—L362。
- ch34—ch37：全部自动抽取卡。

撞名处理：保留既有主库卡，旧卡加 -auto-chNN 后缀补入，并在证据表内同步改 ku_id。
"""
import json
import os
import re
import shutil
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCH = os.path.join(ROOT, "07-drafts", "auto-extract-ch26-ch37")
MANIFEST = os.path.join(ARCH, "manifest.json")
UNITS = os.path.join(ROOT, "03-knowledge", "units")
EVIDENCE = os.path.join(ROOT, "03-knowledge", "evidence")
CATALOG = os.path.join(ROOT, "04-processing", "catalog")


def norm(p):
    return p.replace("\\", "/")


def location_of(item):
    path = os.path.join(ROOT, norm(item["unit"]))
    with open(path, encoding="utf-8") as f:
        text = f.read(2000)
    m = re.search(r"location: L([0-9]+)", text)
    return int(m.group(1)) if m else -1


def main():
    with open(MANIFEST, encoding="utf-8") as f:
        manifest = json.load(f)

    existing = set()
    for dirpath, _, filenames in os.walk(UNITS):
        for name in filenames:
            if name.endswith(".md"):
                existing.add(name[:-3])

    selected = []
    for item in manifest["items"]:
        chapter = item["chapter"]
        if chapter >= 34:
            selected.append(item)
        elif chapter == 33 and location_of(item) >= 364:
            selected.append(item)

    by_chapter = Counter()
    renamed = []
    restored = 0

    for item in selected:
        chapter = item["chapter"]
        old_slug = item["slug"]
        new_slug = old_slug
        if new_slug in existing:
            base = "%s-auto-ch%02d" % (old_slug, chapter)
            new_slug = base
            n = 2
            while new_slug in existing:
                new_slug = "%s-%d" % (base, n)
                n += 1
            renamed.append((old_slug, new_slug, chapter))
        existing.add(new_slug)

        src_unit = os.path.join(ROOT, norm(item["unit"]))
        src_ev = os.path.join(ROOT, norm(item["evidence"]))
        typ = item["type"]
        dst_unit_dir = os.path.join(UNITS, typ)
        dst_ev_dir = os.path.join(EVIDENCE, typ)
        os.makedirs(dst_unit_dir, exist_ok=True)
        os.makedirs(dst_ev_dir, exist_ok=True)
        dst_unit = os.path.join(dst_unit_dir, new_slug + ".md")
        dst_ev = os.path.join(dst_ev_dir, new_slug + ".md")

        shutil.copyfile(src_unit, dst_unit)
        if new_slug != old_slug:
            with open(src_ev, encoding="utf-8") as f:
                ev_text = f.read()
            ev_text = ev_text.replace(old_slug, new_slug)
            with open(dst_ev, "w", encoding="utf-8") as f:
                f.write(ev_text)
        else:
            shutil.copyfile(src_ev, dst_ev)

        by_chapter[chapter] += 1
        restored += 1

    copied_catalogs = []
    src_cat = os.path.join(ARCH, "catalog")
    for name in sorted(os.listdir(src_cat)):
        if re.search(r"ch3[4-7]-", name):
            dst = os.path.join(CATALOG, name)
            if not os.path.exists(dst):
                shutil.copytree(os.path.join(src_cat, name), dst)
                copied_catalogs.append(name)

    print("恢复卡片 %d 张" % restored)
    print("按章：%s" % dict(sorted(by_chapter.items())))
    print("撞名改写 %d 张" % len(renamed))
    for old, new, chapter in renamed:
        print("  ch%02d %s -> %s" % (chapter, old, new))
    print("补入台账目录 %d 个" % len(copied_catalogs))
    for name in copied_catalogs:
        print("  %s" % name)


if __name__ == "__main__":
    main()
