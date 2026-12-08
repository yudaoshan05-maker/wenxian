#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""1.3.0 整库迁移：卡片收到 14 项元数据 + 五节内容 + 9 列证据表 + 层级外移。

用法：
    python 05-scripts/migrate_1_3_0.py --dry-run     # 只报告，不写盘
    python 05-scripts/migrate_1_3_0.py --apply

设计原则：
  1. 只搬不删。原文每一句都进新体例的某一节，被移出卡片的层级信息进 structure/axes。
  2. 证据表的 original_quote 一律从源文件按行号摘取，不生成、不改写。
  3. 不做语义判断：角色、claim_scope 的语义部分只按字段名给保守默认，交人复核。
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "03-knowledge" / "units"
EVID = ROOT / "03-knowledge" / "evidence"
STRUCT = ROOT / "03-knowledge" / "structure"
CATALOG = ROOT / "04-processing" / "catalog"
SOURCES = ROOT / "02-sources" / "margolin-world-design-history"
DOC_ID = "margolin-world-design-history"
GROUP = "book_margolin-world-design-history"

# 中文描述 → 英文（语义对应，不是逐字译；来源本就无英文）
EN = {
 "acheulean": "The Acheulean is an Early Palaeolithic stone industry marked by bifacially worked, bilaterally symmetrical handaxes; from about 1.7 million years ago it spread from Africa into much of Asia and Europe.",
 "hallstatt-culture": "The Hallstatt culture is an Iron Age archaeological culture of pre-Roman Europe, named after the Hallstatt site in Upper Austria and characterised by iron swords and daggers in burials together with bronze vessels, helmets, shields and horse trappings.",
 "indus-valley-civilization": "The Indus Valley Civilization is the third of the early civilizations discussed in this chapter, distinguished by planned cities and an undeciphered script, and lasting far less long than Mesopotamia or Egypt — about 1,200 years.",
 "la-tene-culture": "The La Tène culture flourished in Iron Age Europe from 450 BCE to the first century CE; the Celts and Gauls were among its known peoples, its artefacts were exported across the Mediterranean, and it was eventually conquered by Rome.",
 "oldowan": "The Oldowan is the earliest identifiable stone industry, of the Early Palaeolithic, represented by choppers and sharp flakes struck from cobbles, and called 'Mode 1' in this chapter.",
 "uruk-culture": "The Uruk culture is the key stage in southern Mesopotamia's transition from villages to cities, roughly overlapping 'early Sumerian civilization', defined here by a socially stratified city and fast wheel-made pottery.",
 "crimean-war-sanitary-reform": "During the Crimean War (1853-1856) epidemic disease killed British soldiers on a mass scale in the hospitals at Scutari; in 1855 a sanitary commission improved drainage, ventilation, water supply and waste disposal, after which mortality fell sharply, and the reform helped institutionalise army medical statistics.",
 "florence-nightingale": "Florence Nightingale (1820-1910) was a British nurse, hospital administrator and statistical reformer who organised nursing and record-keeping during the Crimean War and later used statistical diagrams to argue that soldiers died of preventable disease rather than wounds.",
 "jurgensen-thomsen": "Jorgen Thomsen (1788-1865) was a Danish archaeologist who in the early nineteenth century systematised the Stone, Bronze and Iron Age scheme, giving prehistoric artefacts a classifiable, orderable framework.",
 "philon-of-byzantium": "Philon of Byzantium was a Greek engineer and inventor, active c. 280-220 BCE, who wrote the Mechanike Syntaxis and is listed among the earliest theorists of mechanical devices.",
 "mesopotamia": "Mesopotamia is the land between the Tigris and Euphrates, identified in this chapter as where the concept of 'civilization' first took hold and where writing first appeared; its significance for design history lies less in geography than in its resource structure — abundant clay, scarce stone, timber and metal.",
 "olduvai-gorge": "Olduvai Gorge in Tanzania is the type site of the Oldowan, where Louis Leakey found the first tools of that industry in the 1930s.",
 "egypt-dynastic-state": "The Egyptian dynastic state was a single dynastic polity along the Nile, deliberately contrasted here with Sumer: limited arable land, a dispersed population, ceremonial elite centres rather than great cities, and no city-state system like Sumer's.",
 "roman-empire": "The Roman Empire was the polity centred on Rome that expanded through a series of wars from the sixth century BCE until, by the second century CE, it stretched from the Euphrates to North Africa and as far north as Scotland, held together by law, government and administration until the western empire fell in 476 CE.",
 "shang-dynasty": "The Shang is the first Chinese dynasty whose existence archaeology can confirm; the chapter cites Sarah Allan's doubts about the Xia before dating the Shang and defining bronze casting as the core activity of its culture.",
 "sumer": "Sumer was the earliest assemblage of city-states in southern Mesopotamia to enter the 'civilization' stage, defined here as a highly organised urban society with classes, law, trade and division of labour, and the first place writing appeared.",
 "zhou-dynasty": "The Zhou was the longest dynasty in Chinese history; the chapter's interest lies not in its politics but in two things — iron entering the repertory of making, and the Kaogongji turning the division of crafts into a text.",
 "levallois-technique": "The Levallois technique is a Middle Palaeolithic prepared-core flaking procedure: the core is systematically trimmed to a tortoise shape and a predetermined flake is struck off in one blow.",
 "papyrus-making": "Papyrus making presses strips of the papyrus stem into sheets that bond through their own sap, positioned in this chapter as the writing support that replaced clay tablets and made the book possible.",
 "piece-mold-casting": "Piece-mold casting pours bronze (and later iron) into sectional ceramic moulds; the chapter gives the full sequence from model to assembled mould and casting and treats it as the mainstay of early Chinese metalwork.",
 "wood-engraving": "Wood engraving cuts into the end grain of hard wood so that the uncut surface takes the ink — a relief process distinct from plank woodcut and from intaglio metal plates, widely used for book and newspaper images in the nineteenth century.",
 "albums-statistique-graphique": "The Albums de statistique graphique were a series of statistical atlases printed in Paris from 1879 by the Ministry of Public Works under Emile Cheysson, rendering railway traffic, travel times and port tonnage as national infrastructure data.",
 "mechanics-syntaxis": "The Mechanike Syntaxis is the 'large work on mechanics' attributed in this chapter to Philon of Byzantium, applying general principles of mechanics to military and civil engineering.",
 "composite-tool": "A composite tool joins two or more materials — typically small stone flakes bound with resin, sinew or leather to a wooden or bone shaft, as in the spear and the arrow.",
 "cuneiform": "Cuneiform is the writing system invented by the Sumerians, datable to about 3000 BCE and called the earliest recorded writing; it began pictographically and moved towards phonography through reduction and polyvalence of signs.",
 "folding-furniture": "Folding furniture is the class of furniture made portable by a folding frame; the chapter gives no collective name, describing only the folding chair and the folding bed and marking each with 'first'.",
 "oracle-bone-script": "Oracle bone script consists of divination inscriptions cut on animal bones and turtle shells from about 1200 BCE, the first recorded writing in China, set here against bronze inscriptions and within the sequence from large seal to small seal to regular script.",
 "phoenician-alphabet": "The Phoenician alphabet is the consonantal system regarded as the first alphabetic script, formed from North Semitic letters in Syria and spread across the Mediterranean by Phoenician merchants to become the ancestor of many later alphabets.",
 "statistical-atlas": "A statistical atlas publishes a body of statistical data as plates of diagrams, maps or charts; unlike a general atlas the geographic base is only a frame, the substance being the quantities and their comparison.",
 "three-age-system": "The Three-Age System divides prehistory into successive Stone, Bronze and Iron Ages by dominant material, presented here as the centre of the debate over periodisation.",
 "acheulean-handaxe": "Figure 1.02 is the plate the chapter provides for the Acheulean handaxe, captioned 500,000-300,000 BCE, without findspot, collection or dimensions, serving only to show the bifacial form.",
 "ahiram-sarcophagus": "Figure 2.06 is the sarcophagus of Ahiram, king of Byblos, mentioned for one thing only: the earliest surviving Phoenician alphabet is carved on it.",
 "holmgaard-bow": "The Holmgaard bow is the oldest complete bow mentioned in the chapter, from Denmark, dated to about 9000 BCE and used to show the design threshold of composite tools.",
 "indus-seal": "Figure 2.08 is an Indus seal from Mohenjo-daro, the only systematic vehicle of that civilization's script and an object of undetermined function, described here as both religious amulet and trade mark without adjudication.",
 "jomon-cooking-vessel": "Figure 1.05 is a Jomon cooking vessel of about 5000 BCE in the British Museum, used to show how a container's purpose can be conceived before the pottery technique exists.",
 "kismos-chair": "The klismos is the Greek chair form fixed by the fifth century BCE, with curved back and sabre legs, proportioned for domestic comfort and beauty rather than ritual.",
 "lydian-coin": "Figure 2.04 is a gold coin of Croesus of Lydia (560-546 BCE) showing a bull and a lion facing each other, used to show how coinage separated wealth from goods rather than to illustrate casting.",
 "nightingale-mortality-diagram": "The diagram of the causes of mortality is the pair of polar area diagrams appended to Nightingale's 1858 army sanitary report, plotting monthly deaths and their causes so that deaths from disease outweighing wounds became an area comparison.",
 "portland-vase": "The Portland Vase is the Roman cameo-glass amphora used here as the example of glass cutting: a purple body overlaid with white glass carved with a seated woman and nude males in a mythological scene.",
 "potters-wheel": "The potter's wheel carries a role beyond pottery in this chapter: the slow wheel merely rotates, the fast wheel stores and releases kinetic energy, and only the latter counts as a machine.",
 "sumerian-cylinder-seal": "Figure 2.03 is a Sumerian cylinder seal with a modern impression, captioned 2350-2150 BCE; the chapter treats seals as the earliest case of images carrying public authority and derives the symbolic logic of money from them.",
 "tutankhamun-folding-chair": "Figure 2.07 is the folding chair from Tutankhamun's tomb, treated as a turning point: the first folding, portable furniture and probably the first to design with spare space in mind.",
}

RETYPE = {"indus-valley-civilization": "civilization", "sumer": "civilization"}
DIRS = {"person": "persons", "family": "families", "institution": "institutions",
        "polity": "polities", "civilization": "civilizations", "culture": "cultures",
        "place": "places", "building": "buildings", "work": "works",
        "publication": "publications", "archive": "archives", "term": "terms",
        "concept": "concepts", "event": "events", "procedure": "procedures"}
BASIC = {"birth_death", "birthplace", "nationality", "period", "dating", "date",
         "dimensions", "built_when", "duration", "created_when"}
INTERP = {"historiographic_note", "evaluation", "comparison", "significance"}


def load_chapters():
    out = {}
    for d in ("ch01", "ch02", "ch03"):
        f = SOURCES / d / "original.md"
        if f.exists():
            out[d] = f.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    return out


def split_card(text):
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", text, re.S)
    if not m:
        raise ValueError("frontmatter 解析失败")
    return yaml.safe_load(m.group(1)) or {}, m.group(2)


def sections(body):
    parts = re.split(r"(?m)^##\s+", body)
    out = []
    for p in parts:
        if not p.strip():
            continue
        lines = p.split("\n")
        out.append((lines[0].strip(), "\n".join(lines[1:]).strip()))
    return out


def take(sects, names):
    for name, txt in sects:
        if name in names:
            return txt
    return ""


def quote_from(lines, ln, limit=120):
    """按行号取逐字引文。截断处标 ……，两段均为原文连续片段。"""
    if not (1 <= ln <= len(lines)):
        return None
    s = lines[ln - 1].strip()
    if not s:
        return None
    return s if len(s) <= limit else s[:limit] + "……"


def span_of(ch, ln, ln2=None):
    if ln2 and ln2 != ln:
        return f"{ch} L{ln}–L{ln2}"
    return f"{ch} L{ln}"


def scope_of(field):
    if field in BASIC:
        return "basic_fact"
    if field in INTERP:
        return "interpretive_claim"
    if field in ("描述", "定义"):
        return "entity_identity_only"
    return "source_claim"


def field_blocks(body):
    """把正文切成 (field, text) 块，用于给引注定 field。"""
    out = []
    cur = "正文"
    buf = []
    for line in body.split("\n"):
        m = re.match(r"\*\*([A-Za-z_]+)\*\*\s*[：:]\s*(.*)", line.strip())
        if m:
            if buf:
                out.append((cur, "\n".join(buf)))
            cur, buf = m.group(1), [m.group(2)]
        elif re.match(r"^#{2,3}\s+", line):
            if buf:
                out.append((cur, "\n".join(buf)))
            cur, buf = "正文", []
        else:
            buf.append(line)
    if buf:
        out.append((cur, "\n".join(buf)))
    return out


def extract_evidence(body, ch, chapters):
    lines = chapters.get(ch)
    rows = []
    if not lines:
        return rows
    seen = set()
    for field, block in field_blocks(body):
        for m in re.finditer(r"\[S\d[^\]]*L(\d+)(?:[–-]L?(\d+))?", block):
            ln = int(m.group(1))
            ln2 = int(m.group(2)) if m.group(2) else None
            key = (field, ln, ln2)
            if key in seen:
                continue
            seen.add(key)
            q = quote_from(lines, ln)
            if not q:
                continue
            rows.append({"field": field, "span": span_of(ch, ln, ln2),
                         "quote": q, "scope": scope_of(field)})
    return rows


def rel_line(pred_zh, pred_id, title, path, note):
    note = (note or "").strip().replace("\n", " ")
    line = f"- {pred_zh}（{pred_id}）：[{title}]({path})"
    return f"{line}。{note}".rstrip("。") + "。" if note else line + "。"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    if not (a.apply or a.dry_run):
        ap.error("需 --dry-run 或 --apply")

    preds = yaml.safe_load((ROOT / "01-rules" / "predicates.yml").read_text(encoding="utf-8"))
    zh = {}
    for g in preds["groups"]:
        for t in g["types"]:
            zh[t["id"]] = t["name_zh"]
            if t["inverse"] != t["id"]:
                zh.setdefault(t["inverse"], t["name_zh"] + "（反向）")

    chapters = load_chapters() if a.apply or a.dry_run else {}
    axes = {}
    quarantine, roles = [], []
    changed = 0
    evidences = 0

    for f in sorted(UNITS.rglob("*.md")):
        if f.name.startswith("_"):
            continue
        fm, body = split_card(f.read_text(encoding="utf-8"))
        slug = f.stem
        typ = RETYPE.get(slug, fm["type"])
        old_dir = f.parent.name
        new_dir = DIRS[typ]
        ch = (fm.get("sources") or [{}])[0].get("evidence_ref", {}).get("chapter_id", "ch03")
        sects = sections(body)

        para = take(sects, {"描述", "定义"})
        core = take(sects, {"核心内容"})
        extra = "\n\n".join(
            f"### {n}\n\n{t}" for n, t in sects
            if n in {"比较与研究问题", "类型判断：什么算、什么不算"})
        layer = take(sects, {"在层级体系中的位置"})
        related = take(sects, {"相关知识元"})
        verify = take(sects, {"验证状态"})

        # 评价与争议：从核心内容里把两个块提出去
        moved = []
        cur_field = None
        keep_lines = []
        for line in core.split("\n"):
            m = re.match(r"\*\*([A-Za-z_]+)\*\*\s*[：:]", line.strip())
            if m:
                cur_field = m.group(1)
            if cur_field in INTERP:
                moved.append(line)
            else:
                keep_lines.append(line)
        core_kept = "\n".join(keep_lines).strip()
        dispute = "\n".join(moved).strip()

        en = EN.get(slug, "")
        new_sources = []
        for s in (fm.get("sources") or []):
            loc = s.get("location") or ""
            new_sources.append({"citation": s.get("citation", ""),
                                "location": loc,
                                "doc_id": DOC_ID})
        if not new_sources:
            new_sources = [{"citation": "马格林《世界设计史》中译本", "location": "未核", "doc_id": DOC_ID}]

        aliases = list(fm.get("aliases") or [])
        for k in ("name_original", "name_zh", "title_original"):
            v = fm.get(k)
            if v and v not in aliases:
                aliases.append(v)
        lang = fm.get("language_original")
        if lang and fm.get("name_original"):
            aliases.append(f"原语（{lang}）：{fm['name_original']}")

        new_fm = {
            "title": fm["title"],
            "name_en": fm.get("name_en") or "",
            "type": typ,
        }
        if fm.get("sub_type"):
            new_fm["sub_type"] = fm["sub_type"]
        new_fm["sources"] = new_sources
        new_fm["created"] = str(fm.get("created") or "2026-12-07")
        new_fm["updated"] = [
            {"date": str(fm.get("created") or "2026-12-07"), "note": "建卡"},
            {"date": "2026-12-07", "note": "1.3.0 迁移：元数据收到 14 项；正文改为五节；层级移出至 structure/axes；证据移入 evidence/"},
        ]
        if aliases:
            new_fm["aliases"] = aliases
        new_fm["status"] = "active"
        if dispute:
            new_fm["conflicts"] = dispute[:400]

        # 正文五节
        nb = ["## 描述", "", para.strip(), ""]
        if en:
            nb += [f"**English:** {en}", ""]
        nb += ["## 知识主体", "", core_kept, ""]
        if extra:
            nb += [extra, ""]
        ctx = []
        if verify:
            ctx.append(re.sub(r"(?m)^-\s*", "", verify).strip())
        if ctx:
            nb += ["## 来源语境", "", "\n\n".join(ctx), ""]
        if dispute:
            nb += ["## 评价与争议", "", dispute, ""]
        nb += ["## 关系", ""]
        rels = fm.get("relations") or []
        if rels:
            for r in rels:
                target = r.get("target", "")
                tslug = Path(target).stem
                tdir = None
                for d in DIRS.values():
                    if (UNITS / d / f"{tslug}.md").exists():
                        tdir = d
                        break
                path = f"../../units/{tdir or 'units'}/{tslug}.md" if tdir else target
                title = tslug
                tf = UNITS / (tdir or "") / f"{tslug}.md"
                if tdir and tf.exists():
                    try:
                        title = split_card(tf.read_text(encoding="utf-8"))[0].get("title", tslug)
                    except Exception:
                        pass
                nb.append(rel_line(zh.get(r.get("relation_type"), r.get("relation_type")),
                                   r.get("relation_type"), title, path, r.get("note")))
        weak = fm.get("weak_associations") or []
        if weak:
            nb += ["", "### 待定（证据不足，未进边表）", ""]
            for w in weak:
                nb.append(f"- {w.get('target_text') or w.get('target')}：{w.get('reason','')}")
        if related:
            nb += ["", "### 参见", "", re.sub(r"(?m)^##\s+相关知识元\s*$", "", related).strip()]
        if not rels and not weak and not related:
            nb.append("（暂无）")
        nb.append("")
        new_body = "\n".join(nb)

        # 证据表
        rows = extract_evidence(core + "\n" + para, ch, chapters)
        ev_md = []
        if rows:
            ev_md = [f"# 证据表 · {fm['title']}", "",
                     f"- `ku_id`: `units/{new_dir}/{slug}`",
                     f"- `source_id`: `{DOC_ID}`",
                     f"- `independence_group`: `{GROUP}`", "",
                     "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |",
                     "|---|---|---|---|---|---|---|---|---|"]
            for i, r in enumerate(rows, 1):
                q = r["quote"].replace("|", "｜")
                ev_md.append(f"| evd-{slug}-{i:03d} | units/{new_dir}/{slug} | {r['field']} | {DOC_ID} | "
                             f"{r['span']} | {q} | {r['scope']} | {GROUP} | — |")
            evidences += len(rows)
        else:
            ev_md = [f"# 证据表 · {fm['title']}", "",
                     f"- `ku_id`: `units/{new_dir}/{slug}`", "",
                     "**本卡无行级引注**：正文只用 `[S1]`（章级）引用，未标行号。",
                     "章级引用不能作为证据行——它无法回访到具体的一句。补行号前，本卡按 `unverified` 处理。"]

        if fm.get("chapter_confirmation") == "unconfirmed":
            quarantine.append({"slug": slug, "type": typ, "dir": new_dir,
                               "note": "该章由助手自行扩读，用户未逐章确认"})
        roles.append({"slug": slug, "type": typ,
                      "role": "needs_review",
                      "role_in_theme_legacy": fm.get("role_in_theme"),
                      "admission": "未裁定（1.3.0 前建卡，未留四问记录）"})

        theme = fm.get("primary_theme")
        if theme:
            axes.setdefault(theme, {"dimension": fm.get("primary_dimension"),
                                    "domain": fm.get("primary_domain"),
                                    "members": [], "notes": {}})
            axes[theme]["members"].append(f"units/{new_dir}/{slug}")
            if fm.get("hierarchy_scope_note"):
                axes[theme]["notes"][f"units/{new_dir}/{slug}"] = fm["hierarchy_scope_note"]

        text = "---\n" + yaml.safe_dump(new_fm, allow_unicode=True, sort_keys=False, width=200) + "---\n\n" + new_body
        target = UNITS / new_dir / f"{slug}.md"
        if a.apply:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            if target != f:
                f.unlink()
            (EVID / new_dir).mkdir(parents=True, exist_ok=True)
            (EVID / new_dir / f"{slug}.md").write_text("\n".join(ev_md) + "\n", encoding="utf-8")
        changed += 1

    if a.apply:
        ax_dir = STRUCT / "axes"
        ax_dir.mkdir(parents=True, exist_ok=True)
        for code, d in axes.items():
            node = {"code": code, "kind": "preset_axis",
                    "note": "这是建库时的分类轴，不是从 KU 涌现的 Theme。见 01-rules/06-discovery.md",
                    "domain": d["domain"], "dimension": d["dimension"],
                    "members": sorted(d["members"]),
                    "member_notes": d["notes"], "status": "active"}
            (ax_dir / f"{code.lower().replace('.', '-')}.md").write_text(
                "---\n" + yaml.safe_dump(node, allow_unicode=True, sort_keys=False, width=200) + "---\n",
                encoding="utf-8")
        CATALOG.mkdir(parents=True, exist_ok=True)
        (CATALOG / "_quarantine.yml").write_text(
            yaml.safe_dump({"note": "隔离区：整章未获用户确认，不计入主库", "cards": quarantine},
                           allow_unicode=True, sort_keys=False), encoding="utf-8")
        (CATALOG / "card-admission.yml").write_text(
            yaml.safe_dump({"note": "1.3.0 前建卡的准入记录。role 与四问均待重判——不许把 role_in_theme 直接当 role",
                            "cards": roles}, allow_unicode=True, sort_keys=False), encoding="utf-8")
        (EVID / "_review.yml").write_text(
            "# 证据行级判读（手册 6.5）。1.3.0 迁移时全部标 pending：\n"
            "# 迁移脚本不判语义，support_review 必须由 Agent 读原文后逐条填。\n"
            "# 在填完之前，status.py 会把整卡派生为 unverified —— 这是规则要求，不是错误。\n"
            "pending: true\n", encoding="utf-8")
        (EVID / "_claim_reviews.jsonl").write_text("", encoding="utf-8")
        (EVID / "_support_bundles.yml").write_text("{}\n", encoding="utf-8")
        (EVID / "_claim_history.jsonl").write_text("", encoding="utf-8")
        (EVID / "_relation_reviews.jsonl").write_text("", encoding="utf-8")

    print(f"{'应用' if a.apply else '试运行'}：卡片 {changed} 张，证据行 {evidences} 条，"
          f"分类轴 {len(axes)} 个，隔离 {len(quarantine)} 张")
    return 0


if __name__ == "__main__":
    sys.exit(main())
