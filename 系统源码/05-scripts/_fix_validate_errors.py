# -*- coding: utf-8 -*-
"""清理全库校验中的 E009 / E023 / E030 / E031 遗留错误。"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UNITS = os.path.join(ROOT, "03-knowledge", "units")
EVIDENCE = os.path.join(ROOT, "03-knowledge", "evidence")


def iter_md(root):
    for dp, _, fn in os.walk(root):
        for name in fn:
            if name.endswith(".md"):
                yield os.path.join(dp, name)


def rewrite(path, old, new):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if old not in text:
        return False
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.replace(old, new))
    return True


def rename_slug(old, new):
    for root in (UNITS, EVIDENCE):
        for dp, _, fn in os.walk(root):
            if old + ".md" in fn:
                src = os.path.join(dp, old + ".md")
                dst = os.path.join(dp, new + ".md")
                os.rename(src, dst)
    for root in (UNITS, EVIDENCE):
        for path in iter_md(root):
            rewrite(path, old, new)


def fix_links():
    fixes = {
        "persons/alexander-kostellow.md": (["../../units/pratt-institute.md"], ["../institutions/pratt-institute.md"]),
        "persons/alfred-krupp.md": (["../institutions/krupp-ch27.md"], ["../institutions/krupp.md"]),
        "persons/marianne-willisch.md": (["../../units/chicago-workshop.md"], ["../institutions/chicago-workshop.md"]),
        "persons/oscar-wilde.md": (["../publications/ballad-of-reading-gaol.md"], ["../publications/ballad-of-reading-gaol-ch18.md"]),
        "persons/rowena-reed.md": (["../../units/pratt-institute.md"], ["../institutions/pratt-institute.md"]),
        "persons/walter-baermann.md": (["../../units/design-research-school.md"], ["../institutions/design-research-school.md"]),
        "works/indus-seal.md": (["../../units/cultures/indus-valley-civilization.md"], ["../civilizations/indus-valley-civilization.md"]),
    }
    for rel, (olds, news) in fixes.items():
        path = os.path.join(UNITS, rel)
        for old, new in zip(olds, news):
            rewrite(path, old, new)

    # 目标卡不存在的 kelmscott-press 关系：删行，不造卡。
    for rel in [
        "persons/william-morris-ch10.md",
        "works/chaucer-works-kelmscott.md",
        "works/story-of-glittering-plain.md",
    ]:
        path = os.path.join(UNITS, rel)
        with open(path, encoding="utf-8") as f:
            lines = f.read().splitlines(True)
        kept = [line for line in lines if "kelmscott-press.md" not in line]
        if len(kept) != len(lines):
            with open(path, "w", encoding="utf-8") as f:
                f.writelines(kept)


def remove_illegal_relations():
    rules = {
        "events/cranbrook-industrial-design-dept.md": ["involves_person", "（occurred_in）"],
        "events/nyu-industrial-design.md": ["involves_person"],
        "concepts/baermann-curriculum.md": ["（instantiates）"],
        "concepts/pratt-industrial-design.md": ["（instantiates）"],
        "events/calkins-holden-styling-dept.md": ["（occurred_in）"],
        "events/carnegie-tech-id-course.md": ["（occurred_in）"],
        "events/cranbrook-at-organic-design-1941.md": ["（occurred_in）"],
    }
    for rel, keys in rules.items():
        path = os.path.join(UNITS, rel)
        with open(path, encoding="utf-8") as f:
            lines = f.read().splitlines(True)
        kept = [line for line in lines if not (line.lstrip().startswith("- ") and any(k in line for k in keys))]
        if len(kept) != len(lines):
            with open(path, "w", encoding="utf-8") as f:
                f.writelines(kept)

    # person → institution 的创立/资助语义改用合法反向谓词 founder_of。
    for rel, old in [
        ("persons/george-booth.md", "受…赞助（patronized_by）"),
        ("persons/margaret-burroughs.md", "由…创立（founded_by）"),
    ]:
        rewrite(os.path.join(UNITS, rel), old, "创立者（founder_of）")


def main():
    rename_slug("mandate- presses-beirut", "mandate-presses-beirut")
    rename_slug("científicos", "cientificos")
    fix_links()
    remove_illegal_relations()
    print("已清理悬空链接、非法 evidence_id、非法谓词与 domain/range 错误。")


if __name__ == "__main__":
    main()
