#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""类型适配器：把"这个对象该建什么类型的卡"变成一次可复核的判定。

不是让脚本替人读文本，而是把人的判定拆成四步并留下痕迹：
    抽取候选 → 核验要件 → 打分排序 → 给出决策与补证清单

用法:
    python 05-scripts/adapt.py run --source 02-sources/xxx/ch03/original.md --domain world-design-history
    python 05-scripts/adapt.py extract --source <md>              # 只抽候选，不加判定
    python 05-scripts/adapt.py skeleton --candidates <json> --slug <name>   # 打出卡片骨架
    python 05-scripts/adapt.py backtest                          # 用已有卡回归测试判据

设计约束（对应 01-rules/01-taxonomy.md）:
    1. 类型由"要件"决定，不由关键词出现与否决定。
    2. 证据不足 → hold，不猜。hold 的 missing 就是补证清单。
    3. 反例一票否决。宁可 hold，不可错判。
    4. 脚本不写卡。骨架只落到 _work/，进 units/ 必须人确认。

退出码: 0 = 正常; 1 = 无候选或参数错误; 2 = 环境错误
"""

import argparse
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

try:
    import yaml
except ImportError:
    print("缺少 PyYAML。请运行: python -m pip install pyyaml", file=sys.stderr)
    sys.exit(2)

ROOT = Path(__file__).resolve().parent.parent
RULES_FILE = ROOT / "01-rules" / "type-rules.yml"
DOMAIN_FILE = ROOT / "01-rules" / "domain.yml"
UNITS = ROOT / "03-knowledge" / "units"
# 手册 3.1：分类账在 04-processing/catalog/，报告与队列在 04-processing/reports/
WORK = ROOT / "04-processing"
CATALOG = WORK / "catalog"
REPORTS = WORK / "reports"


def wpath(workdir_rel, name):
    """批次文件落点：triage.yml 属分类账，其余属报告。"""
    base = CATALOG if name == "triage.yml" else REPORTS
    return base / workdir_rel / name

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# 候选名的左边界：抽取正则向左贪婪，会带上前面的从句与修饰。
# 取最后一个"边界词"之后的片段，是中文里切专名最稳的近似做法。
BOUNDARY = [
    "的", "了", "在", "将", "把", "被", "与", "和", "及", "或", "是", "为",
    "从", "由", "对", "于", "至", "到", "使", "让", "而", "也", "都", "就",
    "有", "没有", "成为", "作为", "属于", "包括", "例如", "比如", "其中",
    "其他", "另外", "同时", "此外", "但是", "然而", "因此", "所以", "而且",
    "并且", "以及", "还有", "相比", "由于", "通过", "随着", "到了", "直到",
    "一些", "一种", "某些", "这个", "这些", "那些", "这种", "那种", "所谓",
    "广泛", "大量", "更多", "十分", "非常", "主要", "重要", "早期", "晚期",
    "专业", "著名", "大型", "小型", "新的", "新式", "各式", "各种",
    "这", "那", "其", "该", "整个", "所有", "两种", "三种", "这类", "此类",
    "分为", "称为", "称作", "名为", "用", "负责",
    "看作", "视作", "视为", "像", "样式", "类型", "风格",
    "当", "某一", "某一", "传播", "公众", "大规模", "最终", "各自", "彼此",
]

# 角色名词：人名通常紧跟在角色名之后（"工程师菲隆"）
ROLE = ["工程师", "发明家", "建筑师", "雕刻家", "画家", "陶艺家", "学者", "作家",
        "哲学家", "理论家", "数学家", "抄写员", "石匠", "设计师", "商人", "国王",
        "法老", "皇帝", "大帝", "执政官", "主教", "教皇", "馆长", "居民",
        "考古学家", "统计学家", "护士", "工匠", "匠人"]

# 只由通名构成的名字不是知识元（"城邦""文字"本身不是一张卡）
GENERIC = {    "城邦", "帝国", "王国", "王朝", "文化", "文明", "文字", "字母", "字母表",
    "字体", "技术", "工艺", "方法", "器物", "制品", "遗址", "半岛", "设备",
    "工具", "材料", "容器", "图像", "建筑", "艺术", "社会", "经济", "生活",
    "产品", "作品", "商品", "物品", "工程", "设计", "书写", "雕刻", "铸造",
    "烧制", "制作", "生产", "制造", "考古遗址", "宗教", "政治", "历史",
    "雕像", "花瓶", "水杯", "椅子", "头盔", "金币", "银币", "印章", "战船",
    "文字", "书写", "铭文", "碑文", "手稿", "抄本", "著作", "作品",
    "工厂", "工坊", "作坊", "学校", "学院", "博物馆", "图书馆", "行会", "机构",
}

# 以方位/序数/性状词开头的名字，多半是集合名或片段，不是可指称的单个对象：
# "左书写文字""两种简略字体""者轻便座椅"。它们的共同点是——
# 描述了某一类东西的某个属性，而不是某一个东西本身。
#
# 形状词（圆/方/斜/横/竖）刻意不收：字体与器物常以形状命名
# （方形大写字体 = capitalis quadrata、双耳瓶、圆形穹顶），收了会误杀真术语。
LEAD_QUALIFIER = "左右上下内外前后主次单双大小长短高低新旧真假粗细厚薄宽窄轻重"

# 极少数以方向/性状词开头的真专名，不能被上面那条规则误杀
SAFE_LEAD = {"正仓院", "左宗棠", "右扶风", "单色釉", "大都会艺术博物馆"}

# 片段左端常见的动词/副词残留
LEAD_VERB = ["采用", "发展", "使用", "包括", "出现", "形成", "产生", "制作",
             "制造", "进行", "具有", "成为", "作为", "属于", "位于", "存在",
             "发现", "出土", "收藏", "绘制", "书写", "雕刻", "铸造", "烧制",
             "反映", "体现", "代表", "标志", "构成", "建立", "创造", "发明",
             "用", "负责", "分为", "称为", "属于", "作为"]

# 允许拉丁字母、重音字母、括号连字符：专名常带外文括注（拉坦诺（La Tène）文化）
NAME_CLASS = r"[^，。；：、！？《》\"“”‘’\[\]]"

# 抽取规则：(名称, 正则, 说明)
EXTRACT_RULES = [
    ("culture", re.compile(r"(" + NAME_CLASS + r"{2,16})(文化|文明)"), "文化/文明"),
    ("polity", re.compile(r"(" + NAME_CLASS + r"{2,14})(王朝|帝国|王国|城邦)"), "政治体"),
    ("publication", re.compile(r"《([^》]{1,40})》"), "著作/文献"),
    ("term", re.compile(r"(" + NAME_CLASS + r"{2,14})(字母表|字母|文字|字体)"), "文字/术语"),
    ("person", re.compile(r"(" + NAME_CLASS + r"{2,14})\s?（\s?(?:[A-Za-zÀ-ÿ.,·' ，、]{0,32})?(?:约)?\s?(?:公元前)?\s?\d{2,4}\s*[—–-][^）]{0,20}）"), "人物（带生卒）"),
    ("procedure", re.compile(r"(" + NAME_CLASS + r"{2,12})(铸造|锻造|吹制|烧制|模制|压制|雕刻)(?:技术|工艺|法)?"), "工艺"),
    ("work", re.compile(r"(" + NAME_CLASS + r"{2,16})(双耳瓶|花瓶|基里克斯|杯|碗|壶|椅|桌|床|雕像|石碑|头盔|盾|剑|匕首|大锅|钱币|硬币|印章|水磨|汽转球|战船)"), "器物/作品"),
    ("place", re.compile(r"(" + NAME_CLASS + r"{2,14})(遗址|半岛|河谷|流域|古城)"), "地点"),
    ("institution", re.compile(r"(" + NAME_CLASS + r"{2,12})(工厂|工坊|作坊|学校|学院|博物馆|图书馆|行会)"), "机构"),
]

# 参考文献类章节不是正文，抽取时跳过
SKIP_HEADS = ("参考文献", "文献综述", "著作", "著作章节", "论文", "图片来源")


PROTECT = {"斯堪的纳维亚": "斯堪\u3010纳维亚", "的里雅斯特": "\u3010里雅斯特"}


def trim_surface(s):
    """把贪婪捕获的左侧从句切掉，只留专名主干。"""
    for real, fake in PROTECT.items():
        s = s.replace(real, fake)
    cut = 0
    for tok in BOUNDARY + ROLE:
        i = s.rfind(tok)
        if i >= 0:
            cut = max(cut, i + len(tok))
    s = s[cut:]
    for v in LEAD_VERB:
        if s.startswith(v):
            s = s[len(v):]
    s = re.sub(r"\s+", " ", s).strip(" 　·、，,。；;：:（）()-—–")
    # 未闭合的左括号说明切在了括号中间，截断
    if s.count("（") > s.count("）"):
        s = s[: s.rfind("（")]
    for real, fake in PROTECT.items():
        s = s.replace(fake, real)
    return s.strip(" 　·、，,。；;：:（）()-—–")


def is_proper(s, kind):
    """片段不是专名：含虚词、以通名结尾、过短或过长，一律不入候选。"""
    if not (2 <= len(s) <= 14):
        return False
    if s in GENERIC:
        return False
    if re.search(r"[的了在和与或是把被将从由对而也都就]", s):
        # 专名里合法含"的"的极少数（斯堪的纳维亚）已在 trim 阶段保护，此处仍会命中
        if not any(real in s for real in PROTECT):
            return False
    # 数量词开头是片段，不是实体
    if re.match(r"^[0-9０-９一二三四五六七八九十百千几两]+(个|种|类|件|座|位|名|条|张|幅|页|章|卷|项|处)", s):
        return False
    if kind != "publication" and re.fullmatch(r"[\u4e00-\u9fa5]{0,3}(文化|文明|文字|字母|帝国|王朝|城邦)", s) and len(s) <= 3:
        return False
    # 同一后缀出现两次（"字母表中字母"）几乎一定是抽取片段
    for tok in ("文化", "文明", "文字", "字母", "字体", "帝国", "王朝", "城邦", "遗址"):
        if s.count(tok) >= 2:
            return False
    # 集合名与片段：与专名的区别不在长度，在"能不能指一件东西"
    if s not in SAFE_LEAD:
        if s[0] in LEAD_QUALIFIER:
            return False
        if s.startswith("者") or s.startswith("的") or s.startswith("其"):
            return False
        # 数量词 + 通名后缀 = 描述一个集合（"两种简略字体"）
        if re.match(r"^[0-9０-９一二三四五六七八九十百千几两]", s) and kind != "publication":
            return False
    return True


def dedupe_key(s):
    return re.sub(r"[（(][^）)]*[）)]", "", s).strip()


# ------------------------------------------------------------------ 基础设施
def load_rules():
    with open(RULES_FILE, encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_domain():
    with open(DOMAIN_FILE, encoding="utf-8") as f:
        return yaml.safe_load(f)


def compile_rules(rules):
    det = {k: re.compile(v) for k, v in rules.get("detectors", {}).items()}
    types = []
    for t in rules["types"]:
        t = dict(t)
        t["_strong"] = [re.compile(p) for p in t.get("strong", [])]
        t["_medium"] = [re.compile(p) for p in t.get("medium", [])]
        t["_veto"] = [re.compile(p) for p in t.get("veto", [])]
        t["_names"] = [(re.compile(n["pattern"]), n["weight"]) for n in t.get("name_forms", [])]
        t["_subs"] = [(s["id"], re.compile(s["pattern"])) for s in t.get("sub_types", [])]
        types.append(t)
    return det, types


def read_source(path):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    return text.replace("\r\n", "\n").split("\n")


def clean_surface(s):
    s = s.strip(" 　·、，,。；;：:（）()")
    changed = True
    while changed:
        changed = False
        for stop in LEAD_STOP:
            if s.startswith(stop) and len(s) > len(stop) + 1:
                s = s[len(stop):]
                changed = True
    return s.strip(" 　·、，,。；;：:（）()")


def heading_index(lines):
    """返回 [(行号, 层级, 标题)]，行号从 1 开始。"""
    out = []
    in_fence = False
    for i, ln in enumerate(lines, 1):
        if ln.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", ln)
        if m:
            out.append((i, len(m.group(1)), m.group(2).strip()))
    return out


def section_of(idx, heads):
    cur = ""
    for (hi, lvl, title) in heads:
        if hi <= idx and lvl <= 3:
            cur = title
    return cur


def skipped(idx, heads):
    sec = section_of(idx, heads)
    return any(s in sec for s in SKIP_HEADS)


# ------------------------------------------------------------------ 抽取
FIG_RE = re.compile(r"图\s?\d+\.\d+")
FIGURE_RADIUS = 40   # 图号与候选名的最大绑定距离（字符）


def nearest_figure(ln, start, end):
    """（保留给单候选场景）候选与最近图号的距离。"""
    hits = [(m.start(), m.end(), m.group(0)) for m in FIG_RE.finditer(ln)]
    if not hits:
        return None
    best = min(hits, key=lambda h: min(abs(h[0] - end), abs(start - h[1])))
    dist = min(abs(best[0] - end), abs(start - best[1]))
    return best[2] if dist <= FIGURE_RADIUS else None


def assign_figures(found, lines):
    """每个图号只归一个候选：同一行内离它最近的那个。

    图版是"这张图在讲它"的证据，一份证据不能同时发给五张卡。
    旧做法对每个候选各判一次"40 字符内有图号"，于是 L48 里
    《力学》《弹弩》《折光仪》《气体力学》全部拿到了"图 3.03"，
    而那张图画的其实是汽转球。
    """
    for lineno, ln in enumerate(lines, 1):
        for m in FIG_RE.finditer(ln):
            # 图注行（"图 3.05：波特兰花瓶……"）：图号在行首，它标的就是本行讲的对象，
            # 归本行最先出现的那个候选。这比按字符距离算更接近图注本身的语义。
            fig_id = re.sub(r"\s+", "", m.group(0))
            if m.start() <= 2:
                inline = sorted(
                    ((s, key) for key, c in found.items() for (l, s, e) in c.get("spans", []) if l == lineno),
                )
                if inline:
                    figs = found[inline[0][1]].setdefault("figures", [])
                    if fig_id not in figs:
                        figs.append(fig_id)
                    continue

            best, best_d = None, None
            for key, c in found.items():
                for (l, s, e) in c.get("spans", []):
                    if l != lineno:
                        continue
                    d = min(abs(m.start() - e), abs(s - m.end()))
                    if best_d is None or d < best_d:
                        best, best_d = key, d
            if best and best_d is not None and best_d <= FIGURE_RADIUS:
                figs = found[best].setdefault("figures", [])
                if fig_id not in figs:
                    figs.append(fig_id)


def extract(lines, heads):
    found = {}
    for lineno, ln in enumerate(lines, 1):
        if ln.lstrip().startswith("#") or skipped(lineno, heads):
            continue
        for key, pat, hint in EXTRACT_RULES:
            for m in pat.finditer(ln):
                if key == "publication":
                    name = "《" + m.group(1).strip() + "》"
                elif m.lastindex and m.lastindex >= 2:
                    name = trim_surface((m.group(1) or "") + (m.group(2) or ""))
                else:
                    name = trim_surface(m.group(1))
                if not is_proper(name, key):
                    continue
                # 人名的类型形态就是"名 + 生卒/外文括注"。括注只是抽取时的定位器，
                # 不能因为展示要干净就剥掉——否则判型看到的是"菲隆"（3 分），
                # 而不是"菲隆（Philon，约公元前280—公元前220年）"（6 分）。
                id_surface = None
                if key == "person":
                    raw = m.group(0)
                    cut = raw.find(name)
                    id_surface = (raw[cut:] if cut >= 0 else raw).strip(" 　·、，,。；;")
                k = dedupe_key(name)
                cur = found.get(k)
                span = [lineno, m.start(), m.end()]
                if cur is None:
                    found[k] = {
                        "surface": name,
                        "id_surface": id_surface,
                        "hint": hint,
                        "first_line": lineno,
                        "lines": [lineno],
                        "spans": [span],
                        "figures": [],
                        "section": section_of(lineno, heads),
                    }
                else:
                    if lineno not in cur["lines"]:
                        cur["lines"].append(lineno)
                    cur["spans"].append(span)
    assign_figures(found, lines)
    return list(found.values())


def build_context(lines, cand, width):
    """取首次出现所在行（段落）为中心的窗口。行是最小语义单位，不跨段拼接。"""
    idx = cand["first_line"] - 1
    ctx = lines[idx] if 0 <= idx < len(lines) else ""
    # 单行过长时，围绕候选名裁切
    if len(ctx) > width * 2:
        pos = ctx.find(cand["surface"])
        if pos < 0:
            pos = 0
        start = max(0, pos - width)
        ctx = ctx[start:start + width * 2]
    return ctx


# ------------------------------------------------------------------ 判定
def run_detectors(ctx, detectors):
    hits = {}
    for name, pat in detectors.items():
        m = pat.search(ctx)
        hits[name] = bool(m)
    return hits


def name_core_of(s):
    """标题里的括号（英文名、年代、图号）不参与类型判定。
    "商（约公元前 1600—前 1046 年）" 的主体是"商"，不是那个年代。"""
    core = re.sub(r"\s*（[^）]*）\s*$", "", s).strip()
    return core or s


DEFINITIONAL = r"\s*(?:是|即|指的是|指|被称为|称为|称作|属于|是一种|由.{1,20}(?:制成|构成|建造))"


def material_density(cand, ctx):
    """这段材料"在讲它"的程度，0–3。

    旧判据用信号命中数近似信息量，叙述型段落吃亏：整段都在讲拉坦诺文化，
    却因为没出现"遗址/出土"这类模式词被判"过薄"。密度看的是三件事：
    名字在段内的重复次数、字符占比、有没有被下定义。

    注意：占比不能当主指标——中文三字专名在 500 字段落里出现 3 次，
    占比也只有 2%，按占比算会把所有叙述段判死。次数才是主信号。
    """
    name = cand["surface"]
    key = dedupe_key(name)          # 去掉全部括注（外文名、生卒）
    occ = max(ctx.count(name), ctx.count(key) if key else 0)
    share = len(key) * max(occ, 1) / max(len(ctx), 1)

    d = 0
    if occ >= 2:
        d += 1
    if occ >= 3 or (len(key) >= 4 and share >= 0.06):
        d += 1
    core = name_core_of(name)
    if re.search(re.escape(core) + DEFINITIONAL, ctx):
        d += 1
    return min(d, 3)


def score_type(t, ctx, surface, name_core, hits, cfg, id_surface=None):
    # 只有 person 额外吃"整条标题"：人名 + 生卒括号是它独有的形态。
    # id_surface 是抽取时保留括注的原样片段——判型看名字形态，就不能只给它剥干净的裸名。
    probes = [name_core] + ([surface] if t["id"] == "person" else [])
    if t["id"] == "person" and id_surface:
        probes.append(id_surface)
    name_w = max([w for pat, w in t["_names"] for s in probes if pat.search(s)] or [0])
    strong_hits = [p.pattern for p in t["_strong"] if p.search(ctx)]
    medium_hits = [p.pattern for p in t["_medium"] if p.search(ctx)]
    veto_hits = [p.pattern for p in t["_veto"] if p.search(name_core)]
    # 上下文有上限：长文本里什么都提到，不设上限则宽类型必胜
    ctx_score = min(
        len(strong_hits) * cfg["strong"] + len(medium_hits) * cfg["medium"],
        cfg["context_cap"],
    )
    missing = [r for r in t.get("requires", []) if not hits.get(r)]
    need_any = t.get("requires_any") or []
    if need_any and not any(hits.get(r) for r in need_any):
        missing.append("any_of:" + "|".join(need_any))
    return {
        "type": t["id"],
        "name_zh": t["name_zh"],
        "name_weight": name_w,
        "score": name_w + ctx_score - len(veto_hits) * 12,
        "ctx_score": ctx_score,
        "strong": strong_hits,
        "medium": medium_hits,
        "veto": veto_hits,
        "missing": missing,
        "requires_ok": not missing,
    }


def classify(cand, ctx, rules, det, types):
    hits = run_detectors(ctx, det)
    cfg = rules["scoring"]
    name_core = name_core_of(cand["surface"])
    scored = [score_type(t, ctx, cand["surface"], name_core, hits, cfg,
                         cand.get("id_surface")) for t in types]
    # 命中反例的类型不参与"名字决定性"比较，否则被否掉的人名形态仍会挤掉正确类型
    max_name = max([s["name_weight"] for s in scored if not s["veto"]] or [0])
    # 名字形态只有在"足够决定性"（≥5 分）时才排除其他类型；
    # 弱形态（2 分的"像个人名"）不能让 polity 靠边站。
    decisive = max_name >= cfg.get("name_decisive", 5)

    order = {k: i for i, k in enumerate(rules["order"])}
    eligible = [
        s for s in scored
        if s["requires_ok"] and not s["veto"]
        and s["score"] >= cfg["min_score"]
        and (s["name_weight"] >= max_name or not decisive)
    ]
    eligible.sort(key=lambda s: (-s["score"], order.get(s["type"], 99)))
    scored.sort(key=lambda s: (-s["score"], order.get(s["type"], 99)))

    top = scored[0]
    second = scored[1] if len(scored) > 1 else {"score": 0, "type": None, "name_zh": "—"}
    margin = top["score"] - second["score"]

    if eligible:
        best = eligible[0]
        runner = next((s for s in eligible[1:]), None)
        m = best["score"] - (runner["score"] if runner else 0)
        if runner and m < cfg["min_margin"]:
            decision = "hold"
            reason = f"与「{runner['name_zh']}」同分或分差 {m} < {cfg['min_margin']}，需人工裁定边界"
        else:
            decision = "accept"
            reason = "名字形态与要件一致，分差足够"
        chosen = best
    elif top["score"] >= cfg["min_score"]:
        decision = "hold"
        named = [s for s in scored if s["name_weight"] >= cfg.get("name_decisive", 5)
                 and not s["veto"] and s["requires_ok"]]
        chosen = max(named, key=lambda s: s["score"]) if named else top
        if top["name_weight"] < max_name:
            reason = "名字形态更像别的类型，但本类型要件缺失：" + "、".join(top["missing"] or ["—"])
        else:
            reason = "命中信号但关键要件缺失：" + "、".join(top["missing"] or ["—"])
    else:
        decision = "reject"
        chosen = top
        reason = f"最高分 {top['score']} < 门槛 {cfg['min_score']}，证据不足以成类"

    subs = next(t for t in types if t["id"] == chosen["type"])["_subs"]
    sub = next((sid for sid, pat in subs if pat.search(cand["surface"])), None)
    if sub is None:
        sub = next((sid for sid, pat in subs if pat.search(ctx)), None)

    confidence = "high" if chosen["score"] >= 7 and margin >= 4 else (
        "medium" if chosen["score"] >= 4 and margin >= 2 else "low")

    density = material_density(cand, ctx)
    figures = cand.get("figures") or []

    return {
        "surface": cand["surface"],
        "section": cand["section"],
        "first_line": cand["first_line"],
        "hint": cand["hint"],
        "type": chosen["type"] if decision != "reject" else None,
        "type_zh": chosen["name_zh"] if decision != "reject" else None,
        "sub_type": sub,
        "decision": decision,
        "confidence": confidence,
        "score": chosen["score"],
        "margin": margin,
        "reason": reason,
        "evidence": {
            "strong": chosen["strong"],
            "medium": chosen["medium"],
            "veto": chosen["veto"],
            "missing": chosen["missing"],
        },
        "card_gaps": gap_list(chosen["type"], types),
        # 可建档 ≠ 类型判定过关：还要证明它是个"专名"，不是通名
        "occurrences": len(cand.get("spans") or cand.get("lines") or [1]),
        "lines": cand.get("lines") or [cand["first_line"]],
        "density": density,
        "has_figure": bool(figures),
        "figures": figures,
        "has_latin": bool(re.search(r"[（(][^）)]*[A-Za-zÀ-ÿ]{2,}", cand["surface"])),
        "buildable": decision == "accept" and buildable_ok(cand, ctx, chosen, decision, density),
        "ratio": f"{chosen['score']}/{second['score']}",
        "runner_up": second["type"],
        "context_len": len(ctx),
    }


def buildable_ok(cand, ctx, chosen, decision, density=0):
    """专名三证：重复出现 / 图版引用 / 外文括注。通名一个都没有。"""
    if decision != "accept":
        return False
    # 材料量 = 上下文信号 + 密度。信号少但整段在讲它，也算有东西可写；
    # 两者都没有，说明这一句只是顺带提到。
    if chosen["ctx_score"] + density < 2:
        return False
    n = len(cand.get("spans") or cand.get("lines") or [1])
    figure = bool(cand.get("figures"))
    latin = bool(re.search(r"[（(][^）)]*[A-Za-zÀ-ÿ]{2,}", cand["surface"]))
    # 书名自带专名身份，但"只出现过一次、旁边没有图、也没被讲述"的书名
    # 仍是顺带一提（第 3 章《力学》《弹弩》《折光仪》就是这么混进来的）。
    bookish = bool(re.match(r"^《.+》$", cand["surface"])) and (n >= 2 or figure or density >= 1)
    dated_name = bool(re.search(r"（[^）]*\d{2,4}[^）]*）$", cand["surface"]))
    if n < 2 and not figure and not latin and not bookish and not dated_name and density < 2:
        return False
    # 两三个字的纯通名（水壶/战剑/匕首）不是可建档对象
    if len(cand["surface"]) <= 2 and chosen["type"] in ("work", "term", "institution"):
        return False
    return True


def gap_list(tid, types):
    t = next(t for t in types if t["id"] == tid)
    return list(t.get("card_requires", []))


# ------------------------------------------------------------------ 报告
MARK = {"accept": "采纳", "hold": "挂起", "reject": "拒绝"}


def write_report(results, source, out_path, stats):
    lines = []
    a = [r for r in results if r["decision"] == "accept"]
    h = [r for r in results if r["decision"] == "hold"]
    rj = [r for r in results if r["decision"] == "reject"]
    build = [r for r in a if r.get("buildable")]
    thin = [r for r in a if not r.get("buildable")]

    lines.append("# 类型适配报告（自动生成）")
    lines.append("")
    lines.append(f"- 生成时间：{date.today().isoformat()}")
    lines.append(f"- 材料：`{source}`")
    lines.append(f"- 判据：`01-rules/type-rules.yml` v{stats['rules_version']}")
    lines.append(f"- 候选 {stats['total']} → 采纳 {len(a)} / 挂起 {len(h)} / 拒绝 {len(rj)}"
                 f"（采纳率 {len(a) / max(stats['total'], 1):.0%}；"
                 f"其中可建档 {len(build)}，采纳≠可建≠该建）")
    lines.append("")
    lines.append("> 本文由 `05-scripts/adapt.py run` 生成。判定只依据 `type-rules.yml` 的要件与信号，"
                 "不读卡片、不做语义补写。**采纳不等于可以建卡**——它是类型判定过关，"
                 "字段是否填得出来仍取决于材料。")
    lines.append("")

    lines.append(f"## 一、建议建档（{len(build)} 项）")
    lines.append("")
    lines.append("类型已定，且材料给出了足以填字段的细节（上下文得分 ≥2）。")
    lines.append("")
    lines.append("| 候选 | 类型 | sub_type | 置信 | 分数 | 专名证据 | 行 | 章节 |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for x in sorted(build, key=lambda y: (y["type"], y["first_line"])):
        ev = []
        if x.get("occurrences", 1) >= 2:
            ev.append(f"×{x['occurrences']}")
        if x.get("has_figure"):
            ev.append("图版")
        if x.get("has_latin"):
            ev.append("外文")
        lines.append(f"| {x['surface']} | {x['type']} | {x['sub_type'] or '—'} | "
                     f"{x['confidence']} | {x['score']} | {'/'.join(ev) or '—'} | "
                     f"L{x['first_line']} | {x['section'] or '—'} |")
    lines.append("")
    lines.append(f"## 二、仅定类型（{len(thin)} 项，材料过薄）")
    lines.append("")
    lines.append("类型判得出来，但同段只有一句，建卡会成空壳。留作候选，等更多材料。")
    lines.append("")
    lines.append("| 候选 | 类型 | 分数 | 行 |")
    lines.append("|---|---|---|---|")
    for x in sorted(thin, key=lambda y: (y["type"], y["first_line"])):
        lines.append(f"| {x['surface']} | {x['type']} | {x['score']} | L{x['first_line']} |")
    lines.append("")

    lines.append("## 三、挂起（缺要件，附补证清单）")
    lines.append("")
    lines.append("| 候选 | 最可能类型 | 缺什么 | 行 | 下一步 |")
    lines.append("|---|---|---|---|---|")
    for x in sorted(h, key=lambda y: y["first_line"]):
        miss = "、".join(x["evidence"]["missing"]) or "与次优类型分差不足"
        nxt = "补要件后重判" if x["evidence"]["missing"] else "人工裁定边界"
        lines.append(f"| {x['surface']} | {x['type'] or '—'} | {miss} | L{x['first_line']} | {nxt} |")
    lines.append("")

    lines.append("## 四、拒绝（证据不足，立卡即空壳）")
    lines.append("")
    lines.append("| 候选 | 最高分类型 | 分数 | 行 | 原因 |")
    lines.append("|---|---|---|---|---|")
    for x in sorted(rj, key=lambda y: y["first_line"]):
        lines.append(f"| {x['surface']} | {x['type_zh'] or '—'} | {x['score']} | "
                     f"L{x['first_line']} | {x['reason']} |")
    lines.append("")

    lines.append("## 五、类型分布")
    lines.append("")
    cnt = Counter(x["type"] for x in a)
    lines.append("| 类型 | 采纳数 | 候选数（含挂起） |")
    lines.append("|---|---|---|")
    allc = Counter(x["type"] for x in results if x["type"])
    for t, n in cnt.most_common():
        lines.append(f"| {t} | {n} | {allc[t]} |")
    lines.append("")

    lines.append("## 六、判定方法与边界（必读）")
    lines.append("")
    lines.append("1. **要件制**：每个类型定义 2 条左右 `requires` 检测器，全过才可采纳。")
    lines.append("2. **反例一票否决**：候选名命中该类型的 veto 即出局（如「玻璃吹制技术」不会判成 work）。")
    lines.append("3. **分差门槛**：与次优类型分差 < 2 一律 hold，交人裁定，不靠猜。")
    lines.append("4. **本报告只判类型与可建档**：`采纳` 是类型过关，`可建档` 是形态像专名；"
                 "两者都不是建卡决定（第 3 章 66 采纳 → 人工只留 7）。")
    lines.append("5. **抽取有噪声**：正则只认后缀锚点（文化/王朝/字母/器物…），"
                 "会抽出「希腊文化」这类宽泛标签。它们在拒绝区，不是错判，是抽取成本。")
    lines.append("6. **本报告不判层级**：`primary_dimension/theme` 需人工或另行判定，"
                 "脚本不作主题归类——那是语义归纳，不是类型识别。")
    lines.append("")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out_path


def print_summary(results):
    a = [r for r in results if r["decision"] == "accept"]
    h = [r for r in results if r["decision"] == "hold"]
    rj = [r for r in results if r["decision"] == "reject"]
    build = [r for r in a if r.get("buildable")]
    thin = [r for r in a if not r.get("buildable")]
    print(f"候选 {len(results)} → 采纳 {len(a)} / 挂起 {len(h)} / 拒绝 {len(rj)}")
    print()
    if a:
        print("采纳：")
        for x in sorted(a, key=lambda y: (y["type"], y["first_line"])):
            print(f"  {x['surface']:<16} {x['type']:<12} {x['sub_type'] or '':<18} "
                  f"{x['confidence']:<7} L{x['first_line']}")
    if h:
        print("\n挂起：")
        for x in sorted(h, key=lambda y: y["first_line"]):
            miss = "/".join(x["evidence"]["missing"]) or "分差不足"
            print(f"  {x['surface']:<16} {x['type'] or '—':<12} 缺 {miss}")
    if rj:
        print(f"\n拒绝 {len(rj)} 项（最高分低于门槛），明细见报告。")


# ------------------------------------------------------------------ 复核台账
TRIAGE_STATUS = {
    "hold": "未裁定",
    "build": "建卡",
    "defer": "可建待排",
    "reject": "不建",
    "insufficient": "证据不足",
    "merge": "并入已有卡",
}

TRIAGE_HEADER = """\
# 人工复核台账
#
# 这张表是「机器判定 → 人工裁定 → 建卡」的唯一纽带。人工只在表上改三个字段：
# status / reason / merged_into。其余字段由 05-scripts/adapt.py 维护，重跑 run 后会刷新，
# 但不会覆盖这三列。
#
# status 取值：
#   hold          未裁定（默认）。不进建卡队列，可以一直挂着，但 check 会一直报。
#   build         建卡。进 build-queue.md，可用 skeleton 批量出骨架。
#   defer         可建待排。材料够、这批不做。记下来是为了不遗忘，不是为了忘记。
#   reject        不建。通名、片段、重复、非对象。**必须写 reason**，否则下次还会提同一条。
#   insufficient  证据不足。缺要件，等更多材料；看 machine 旁边的 missing。
#   merge         并入已有卡。必须填 merged_into，否则视为未处置。
#
# machine 是机器结论（accept/hold/reject），suggested 是机器建议的处置。
# 两者都不是结论：第 3 章实测，机器 30 条建议建档，人工只留 7 条。
"""


def suggested_status(c):
    """机器私下认为该怎么办。是建议，不是裁定。"""
    if c.get("buildable"):
        return "build"
    if c["decision"] == "reject":
        return "reject"
    if c["decision"] == "accept":
        return "defer"
    return "insufficient" if c["evidence"]["missing"] else "hold"


def build_triage(workdir_rel):
    """生成或刷新 triage.yml。已有的人工填写一律保留。"""
    cfile = wpath(workdir_rel, "candidates.json")
    if not cfile.exists():
        print(f"缺少 {cfile.relative_to(ROOT)}；先跑 adapt.py run", file=sys.stderr)
        return None
    data = json.loads(cfile.read_text(encoding="utf-8"))
    path = wpath(workdir_rel, "triage.yml")
    prev = {}
    prev_meta = {}
    if path.exists():
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        prev_meta = doc.get("meta") or {}
        prev = {it.get("surface"): it for it in doc.get("items", []) if it.get("surface")}

    # id 是稳定键，不是行号。旧写法用 len(items)+1 补号，一旦按 surface 重排，
    # 新条目会拿到别人的号——第 3 章就撞出三组重号（C020/C044/C045）。
    used, nums = set(), []
    for it in prev.values():
        oid = str(it.get("id") or "")
        used.add(oid)
        if re.fullmatch(r"C\d+", oid):
            nums.append(int(oid[1:]))
    next_no = (max(nums) if nums else 0) + 1

    items = []
    for c in sorted(data["candidates"], key=lambda x: x["surface"]):
        old = prev.get(c["surface"], {})
        status = old.get("status")
        if status not in TRIAGE_STATUS:
            status = "hold"
        oid = old.get("id")
        if not oid or oid in {it["id"] for it in items}:
            oid = None
        if oid is None:
            oid = f"C{next_no:03d}"
            next_no += 1
        item = {
            "id": oid,
            "surface": c["surface"],
            # 类型是人工裁定项（手册：判型不许脚本代办）。人工填过就保留人工值，
            # 机器提案只在人工没填时填坑——否则重跑一次就把人判的类型改回机器猜的。
            "type": old.get("type") or (c.get("type") or ""),
            "sub_type": old["sub_type"] if "sub_type" in old else (c.get("sub_type") or ""),
            "proposal": c["decision"],   # 1.3.0：改名。这是提案，不是判决（手册铁律）
            "suggested": suggested_status(c),
            "score": c["score"],
            "confidence": c["confidence"],
            "density": c.get("density", 0),
            "figures": c.get("figures") or [],
            "lines": c.get("lines") or [c["first_line"]],
            "section": c.get("section") or "",
            "status": status,
            "reason": old.get("reason") or "",
            "merged_into": old.get("merged_into") or "",
            # 建卡后回填的卡片 slug。台账与卡的对应不能靠 surface 猜：原文音译
            # （克里斯蒂安斯泰恩森·托姆森）与卡标题（托姆森）本来就常不一致。
            "card": old.get("card") or "",
        }
        # 准入四问的记录。手册 619 行「有卡必须有 admit 记录」——
        # 若重跑只保留 status/reason/merged_into，机器提案过的条目（proposal=accept）
        # 会在下一次刷新时把 admission 抹掉，检查点当场失效。
        # 第 2 章五卡试点实测：C096 是 accept 类，重跑丢了 role 与 admission 两列。
        # 只在有值时写：全表每行多两个空字段，等于把台账泡大一圈。
        if old.get("role"):
            item["role"] = old["role"]
        if old.get("admission"):
            item["admission"] = old["admission"]
        items.append(item)
    # 人工补录的对象（脚本没抽到、人读到并建了卡）不在 candidates 里，
    # 重跑不能把它们抹掉——手册铁律「不删，只标」同样适用于台账。
    seen = {it["surface"] for it in items}
    for surf, old in prev.items():
        if surf not in seen:
            items.append(old)
    meta = {
        "workdir": workdir_rel,
        "source": data["source"],
        "generated": date.today().isoformat(),
        "rules_version": data.get("rules_version"),
        "total": len(items),
    }
    if prev_meta.get("note"):
        meta["note"] = prev_meta["note"]
    body = yaml.safe_dump({"meta": meta, "items": items},
                          allow_unicode=True, sort_keys=False,
                          default_flow_style=False, width=200)
    path.write_text(TRIAGE_HEADER + "\n" + body, encoding="utf-8")
    return path, items


def cards_from_source(source_rel):
    """反查哪些卡引用了这份来源。台账要记"这批到底产出了什么"。

    1.3.0 起 sources 只有 citation / location / doc_id（手册 5.2），
    没有 evidence_ref.source_file 了，所以按 doc_id + citation 里的章号匹配。
    """
    src = str(source_rel).replace("\\", "/")
    parent = "/".join(src.split("/")[-2:])
    chap = re.search(r"ch(\d+)", src)
    chap = int(chap.group(1)) if chap else None
    hit = []
    for p in sorted(UNITS.rglob("*.md")):
        raw = p.read_text(encoding="utf-8", errors="replace")
        m = re.match(r"^---\n(.*?)\n---\n", raw, re.S)
        if not m:
            continue
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError:
            continue
        for s in fm.get("sources") or []:
            ref = str((s.get("evidence_ref") or {}).get("source_file") or "").replace("\\", "/")
            if ref and (ref.endswith(src) or (parent and parent in ref)):
                hit.append(p.stem)
                break
            cit = str(s.get("citation") or "")
            if chap and s.get("doc_id") and (
                    f"第 {chap} 章" in cit or f"第{chap}章" in cit):
                hit.append(p.stem)
                break
    return hit


def write_ledger(workdir_rel, meta, cnt, cards):
    """批次台账：一章一条，可纵向比较成卡率。"""
    path = CATALOG / "ledger.yml"
    doc = {"batches": []}
    if path.exists():
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {"batches": []}
    batches = [b for b in doc.get("batches", []) if b.get("workdir") != workdir_rel]
    total = meta.get("total") or sum(cnt.values())
    batches.append({
        "workdir": workdir_rel,
        "source": meta.get("source"),
        "rules_version": meta.get("rules_version"),
        "updated": date.today().isoformat(),
        "total": total,
        "status": {k: cnt.get(k, 0) for k in TRIAGE_STATUS},
        "decided": total - cnt.get("hold", 0),
        "build_rate": round(cnt.get("build", 0) / max(total, 1), 3),
        "cards": cards,
    })
    batches.sort(key=lambda b: str(b.get("workdir")))
    path.write_text(yaml.safe_dump({"batches": batches}, allow_unicode=True,
                                   sort_keys=False, width=200), encoding="utf-8")
    return path


def prop_of(it):
    """兼容 1.3.0 之前的台账：旧列名 machine，新列名 proposal。"""
    return it.get("proposal") if "proposal" in it else it.get("machine")


def check_triage(workdir_rel):
    """回读台账：校验、统计、出建卡队列、写批次账。"""
    path = wpath(workdir_rel, "triage.yml")
    if not path.exists():
        print(f"缺少 {path.relative_to(ROOT)}；先跑 adapt.py triage", file=sys.stderr)
        return 1
    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    items = doc.get("items") or []
    meta = doc.get("meta") or {}

    problems = []
    for it in items:
        st = it.get("status")
        name = it.get("surface")
        if st not in TRIAGE_STATUS:
            problems.append(f"{name}：status={st!r} 不在枚举内")
        if st == "reject" and not str(it.get("reason") or "").strip():
            problems.append(f"{name}：reject 但没写 reason")
        if st == "merge" and not str(it.get("merged_into") or "").strip():
            problems.append(f"{name}：merge 但没填 merged_into")

    cnt = Counter(it.get("status") for it in items)
    total = len(items)
    build = [it for it in items if it.get("status") == "build"]
    pending_build = [it for it in items if it.get("status") == "hold" and it.get("suggested") == "build"]

    print(f"台账 {workdir_rel}：{total} 条")
    print("  " + " / ".join(f"{k} {cnt.get(k, 0)}" for k in TRIAGE_STATUS))
    print(f"  已裁定 {total - cnt.get('hold', 0)}，未裁定 {cnt.get('hold', 0)}"
          f"（其中 {len(pending_build)} 条机器建议 build）")
    if problems:
        print(f"\n台账问题 {len(problems)} 条：")
        for p in problems:
            print("  - " + p)

    # 建卡队列
    q = wpath(workdir_rel, "build-queue.md")
    lines = [f"# 建卡队列 · {workdir_rel}", ""]
    # 台账写了 build、card 也填了，卡又真的在库里 —— 这条已经建成了，
    # 不该再挂在"待建"里，否则队列永远清不掉，人就不再看它。
    card_slugs = {x.stem for x in UNITS.rglob("*.md") if not x.name.startswith("_")}
    built = [it for it in build if it.get("card") in card_slugs]
    todo = [it for it in build if it.get("card") not in card_slugs]
    lines.append(f"来源：`{meta.get('source')}`　·　裁定建卡 {len(build)} 条"
                 f"（已建 {len(built)} · 待建 {len(todo)}）　·　台账 `triage.yml`")
    lines.append("")
    if built:
        lines.append(f"## 已建（{len(built)} 条，台账已连卡）")
        lines.append("")
        lines.append("| id | 候选 | 卡 | 理由 |")
        lines.append("|---|---|---|---|")
        for it in sorted(built, key=lambda x: x.get("card") or ""):
            lines.append(f"| {it.get('id')} | {it.get('surface')} | `{it.get('card')}` | "
                         f"{it.get('reason') or '—'} |")
        lines.append("")
    if todo:
        lines.append("## 待建")
        lines.append("")
        lines.append("| id | 候选 | 类型 | sub_type | 行 | 图版 | 密度 | 理由 |")
        lines.append("|---|---|---|---|---|---|---|---|")
        for it in sorted(todo, key=lambda x: (x.get("type") or "", x.get("id") or "")):
            lines.append(
                f"| {it.get('id')} | {it.get('surface')} | {it.get('type') or '—'} | "
                f"{it.get('sub_type') or '—'} | "
                f"L{'/'.join(str(x) for x in (it.get('lines') or []))} | "
                f"{' '.join(str(x) for x in (it.get('figures') or [])) or '—'} | {it.get('density', 0)} | "
                f"{it.get('reason') or '—'} |")
        lines.append("")
        lines.append("批量出骨架：")
        lines.append("")
        lines.append(f"```bash\npython 05-scripts/adapt.py skeleton --workdir {workdir_rel}\n```")
    elif not built:
        lines.append("尚无裁定为 build 的候选。")

    # 待排不是"以后再说"，是欠账。每次回读都列出来，否则它会安静地消失。
    defer = [it for it in items if it.get("status") == "defer"]
    if defer:
        lines.append("")
        lines.append(f"## 待排（{len(defer)} 条）")
        lines.append("")
        lines.append("材料够，这批不做。列出来是为了不遗忘——不是归档。")
        lines.append("")
        lines.append("| id | 候选 | 类型 | 行 | 为什么不排期 |")
        lines.append("|---|---|---|---|---|")
        for it in sorted(defer, key=lambda x: x.get("id") or ""):
            lines.append(f"| {it.get('id')} | {it.get('surface')} | {it.get('type') or '—'} | "
                         f"L{'/'.join(str(x) for x in (it.get('lines') or []))} | "
                         f"{it.get('reason') or '—'} |")
        lines.append("")
        lines.append(f"出这批的骨架：`python 05-scripts/adapt.py skeleton --workdir {workdir_rel} --status defer`")
    q.write_text("\n".join(lines) + "\n", encoding="utf-8")

    cards = cards_from_source(meta.get("source") or "")
    lp = write_ledger(workdir_rel, meta, cnt, cards)
    print(f"  建卡队列：{q.relative_to(ROOT)}（{len(build)} 条）")
    print(f"  已建卡：{', '.join(cards) if cards else '无'}")
    print(f"  批次账：{lp.relative_to(ROOT)}")
    return 0 if not problems else 1


# ------------------------------------------------------------------ 子命令
def cmd_run(args):
    rules = load_rules()
    det, types = compile_rules(rules)
    lines = read_source(args.source)
    heads = heading_index(lines)
    cands = extract(lines, heads)
    if not cands:
        print("未抽到候选。检查材料是否为中文正文。", file=sys.stderr)
        return 1
    results = []
    for c in cands:
        ctx = build_context(lines, c, rules["scoring"]["context_chars"])
        results.append(classify(c, ctx, rules, det, types))

    workdir_rel = args.workdir if args.workdir else date.today().isoformat()
    REPORTS.joinpath(workdir_rel).mkdir(parents=True, exist_ok=True)
    CATALOG.joinpath(workdir_rel).mkdir(parents=True, exist_ok=True)
    payload = {
        "source": str(args.source),
        "generated": date.today().isoformat(),
        "rules_version": rules["version"],
        "domain": args.domain,
        "candidates": results,
    }
    wpath(workdir_rel, "candidates.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    stats = {"total": len(results), "rules_version": rules["version"]}
    out = write_report(results, args.source,
                       wpath(workdir_rel, "type-adaptation-auto.md"), stats)
    print_summary(results)
    print(f"\n报告：{out.relative_to(ROOT)}")
    print(f"机读：{wpath(workdir_rel, 'candidates.json').relative_to(ROOT)}")
    return 0


def cmd_audit(args):
    return audit_boundary(args.workdir)


def cmd_triage(args):
    built = build_triage(args.workdir)
    if built is None:
        return 1
    path, items = built
    if args.check:
        return check_triage(args.workdir)
    cnt = Counter(it["status"] for it in items)
    sug = Counter(it["suggested"] for it in items)
    print(f"台账已写入 {path.relative_to(ROOT)}（{len(items)} 条）")
    print("  当前 status：" + " / ".join(f"{k} {cnt.get(k, 0)}" for k in TRIAGE_STATUS))
    print("  机器建议：" + " / ".join(f"{k} {sug.get(k, 0)}"
                                   for k in TRIAGE_STATUS if sug.get(k)))
    print()
    print(f"下一步：编辑 triage.yml，只改 status / reason / merged_into 三列，然后跑")
    print(f"  python 05-scripts/adapt.py triage --workdir {args.workdir} --check")
    return 0


def cmd_extract(args):
    lines = read_source(args.source)
    heads = heading_index(lines)
    cands = extract(lines, heads)
    print(json.dumps(cands, ensure_ascii=False, indent=1))
    return 0


def cmd_skeleton(args):
    rules = load_rules()

    # 新路径：按台账的 build 队列批量出骨架（第 3 章那批 78 条候选就是这么来的）
    if getattr(args, "workdir", None):
        wd = REPORTS / args.workdir
        tpath = wpath(args.workdir, "triage.yml")  # 台账在 catalog/，报告在 reports/
        if not tpath.exists():
            print(f"缺少 {tpath.relative_to(ROOT)}；先跑 adapt.py triage", file=sys.stderr)
            return 1
        doc = yaml.safe_load(tpath.read_text(encoding="utf-8")) or {}
        picks = [it for it in doc.get("items", []) if it.get("status") == args.status]
        if not picks:
            print(f"台账里没有 status={args.status} 的候选", file=sys.stderr)
            return 1
        cfile = wd / "candidates.json"
        cdata = json.loads(cfile.read_text(encoding="utf-8")) if cfile.exists() else {}
        data = {"source": doc["meta"]["source"], "domain": cdata.get("domain")}
        outdir = Path(args.out) if args.out else (wd / "skeletons")
        outdir.mkdir(parents=True, exist_ok=True)

        titles = existing_titles()
        written, clashes = [], []
        for it in picks:
            # 已有同名卡 → 先判 merge，不生成骨架。否则一跑就重复建卡。
            dup = titles.get(it["surface"]) or titles.get(norm_title(it["surface"]))
            if dup:
                clashes.append((it["surface"], dup))
                continue
            t = next((x for x in rules["types"] if x["id"] == it["type"]), None)
            if t is None:
                continue
            c = {
                "surface": it["surface"],
                "type": it["type"],
                "sub_type": it.get("sub_type") or None,
                "confidence": it.get("confidence") or "low",
                "first_line": (it.get("lines") or [1])[0],
                "lines": it.get("lines") or [1],
            }
            fp = outdir / f"{it['id']}.md"
            fp.write_text(render_skeleton(c, t, data), encoding="utf-8")
            written.append(fp)
        try:
            out_rel = outdir.relative_to(ROOT)
        except ValueError:
            out_rel = outdir
        print(f"生成骨架 {len(written)} 个 → {out_rel}")
        if written:
            print("移入 units/ 前必须重命名为英文 slug，并填完所有 TODO。")
        if clashes:
            print(f"\n跳过 {len(clashes)} 条：库内已有同名卡（先判 merge，不重复建）")
            for s, f in clashes:
                print(f"  {s} → {f}")
        return 0

    # 旧路径：按候选名前缀单张生成
    if not args.candidates or not args.slug:
        print("用法：skeleton --workdir <dir>  或  skeleton --candidates <json> --slug <name>",
              file=sys.stderr)
        return 1
    data = json.loads(Path(args.candidates).read_text(encoding="utf-8"))
    pick = None
    for c in data["candidates"]:
        if c["surface"] == args.slug or c["surface"].startswith(args.slug):
            pick = c
            break
    if not pick:
        print(f"未找到候选：{args.slug}", file=sys.stderr)
        return 1
    t = next(x for x in rules["types"] if x["id"] == pick["type"])
    skeleton = render_skeleton(pick, t, data)
    if args.out:
        p = Path(args.out)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(skeleton, encoding="utf-8")
        print(f"骨架已写入 {p}")
    else:
        print(skeleton)
    return 0


def norm_title(s):
    """书名号与括注不参与"同名"比较。
    《力学纲要》（Mechanike Syntaxis）与候选《力学纲要》是同一本书；
    拉坦诺文化（La Tène Culture）与候选拉坦诺（La Tène）文化是同一个文化。"""
    s = re.sub(r"[《》]", "", str(s))
    s = re.sub(r"[（(][^）)]*[）)]", "", s)
    return s.strip()


def existing_titles():
    """库内已有卡的标题 → 文件，用于在出骨架时提醒"可能是重复"。
    精确名、规范化名、aliases 三路都进索引。"""
    out = {}
    for p in sorted(UNITS.rglob("*.md")):
        raw = p.read_text(encoding="utf-8", errors="replace")
        m = re.match(r"^---\n(.*?)\n---\n", raw, re.S)
        if not m:
            continue
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError:
            continue
        rel = str(p.relative_to(UNITS))
        names = [fm.get(k) for k in ("title", "title_zh", "name_zh")]
        names += list(fm.get("aliases") or [])
        for v in names:
            if not v:
                continue
            v = str(v).strip()
            out[v] = rel
            n = norm_title(v)
            if n:
                out.setdefault(n, rel)
    return out


def render_skeleton(c, t, data):
    doc_id = Path(data["source"]).parts[-3] if len(Path(data["source"]).parts) >= 3 else "UNKNOWN"
    chap = Path(data["source"]).stem
    fields = "\n".join(f"**{f}**: TODO —— 材料未给就写「本章未给」，不许补。" for f in t.get("fields", []))
    req = ", ".join(t.get("card_requires", [])) or "无"
    return f"""---
title: "TODO：{c['surface']}（年代待补）"
name_en: "TODO"
type: {c['type']}
sub_type: {c['sub_type'] or 'TODO'}
aliases: []

sources:
  - citation: 'TODO：作者.《书名》第 X 章.'
    location: L{c['first_line']}
    evidence_ref:
      doc_id: {doc_id}
      source_file: {data['source'].replace(chr(92), '/')}
      line_start: {min(c.get('lines', [c['first_line']]))}
      line_end: {max(c.get('lines', [c['first_line']]))}

primary_domain: {data.get('domain') or 'TODO'}
primary_dimension: TODO
primary_theme: TODO
role_in_theme: TODO
hierarchy_scope_note: 待定：类型适配器不作层级判定，此项须人工填写。

relations: []
weak_associations: []

created: {date.today().isoformat()}
updated: {date.today().isoformat()}
version: 1
confidence: low
consensus: tentative
source_count: 1
last_verified: {date.today().isoformat()}
review_due: {(date.today().replace(year=date.today().year + 1)).isoformat()}
evidence_status: unverified
verification_methods: [local_source_reading]
verification_level: L1
---

## 核心内容

<!-- 适配器判定：{c['type']} / {c['sub_type'] or '未定 sub_type'}，置信 {c['confidence']}。
     建卡要件：{req} —— 缺一即 E016/E017 报错。 -->

{fields}

## 在层级体系中的位置

TODO：说明它为什么挂在这个主题下（`hierarchy_scope_note` 的展开）。

## 相关知识元

TODO：每条写成「[卡名](路径)：关系谓词 + 一句依据」。关系必须双向镜像。

## 验证状态

- evidence_status: unverified → 填完后按 01-rules/05-evidence.md 重判
- verification_level: L1
- 已核范围: TODO
- 范围限制: TODO（材料没写的，逐条列在这里）

## 参考文献

### S1 — TODO

- 定位: L{c['first_line']}
- 本地原文: `{data['source'].replace(chr(92), '/')}`
"""


def cmd_backtest(args):
    """用已有卡回归测试判据：卡的类型已知，看适配器能否从正文复现。

    --holdout <workdir>：把该批次裁定建卡的候选单独成组。
    注意它的性质——这些卡建卡时规则已被人工修正过，所以它不是盲测，
    只是「最近一批 vs 更早批次」的差异检查：若留出组明显更差，
    说明规则只对老卡有效，对新材料不成立。
    """
    rules = load_rules()
    det, types = compile_rules(rules)

    holdout, holdout_src = set(), None
    if args.holdout:
        tp = CATALOG / args.holdout / "triage.yml"
        if tp.exists():
            doc = yaml.safe_load(tp.read_text(encoding="utf-8")) or {}
            holdout = {norm_title(it["surface"]) for it in doc.get("items", [])
                       if it.get("status") == "build"}
            holdout_src = args.holdout
            print(f"留出组来自 {args.holdout}：{len(holdout)} 个候选")
        else:
            print(f"未找到 {tp.relative_to(ROOT)}，按全样本回归", file=sys.stderr)

    rows = []
    for p in sorted(UNITS.rglob("*.md")):
        raw = p.read_text(encoding="utf-8", errors="replace")
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
        if not m:
            continue
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError:
            continue
        true_type = fm.get("type")
        if not true_type:
            continue
        body = m.group(2)
        # 只取核心内容：层级说明与相关卡会混入其他类型的信号，不是判定依据
        core = body
        for stop in ("## 在层级体系中的位置", "## 相关知识元", "## 验证状态", "## 参考文献"):
            cut = core.find(stop)
            if cut > 0:
                core = core[:cut]
        ctx = re.sub(r"[#>*`]", " ", core)[:1200]
        raw_title = str(fm.get("title") or fm.get("title_zh") or fm.get("name_zh") or p.stem)
        cand = {"surface": raw_title.strip(),
                "first_line": 1, "section": "", "hint": ""}
        res = classify(cand, ctx, rules, det, types)
        rows.append({
            "file": str(p.relative_to(UNITS)),
            "title": cand["surface"],
            "true": true_type,
            "pred": res["type"],
            "decision": res["decision"],
            "ok": res["type"] == true_type,
            "score": res["score"],
            "margin": res["margin"],
            "runner": res["runner_up"],
            "reason": res["reason"],
            "group": ("holdout" if norm_title(cand["surface"]) in holdout else "tune")
                     if holdout else "all",
        })

    ok = [r for r in rows if r["ok"]]
    print(f"回归样本 {len(rows)} 张，类型命中 {len(ok)}（{len(ok) / max(len(rows), 1):.1%}）")

    if holdout:
        for g, label in (("tune", "调参组（更早批次）"), ("holdout", "留出组（最近批次）")):
            sub = [r for r in rows if r["group"] == g]
            if not sub:
                continue
            hit = sum(1 for r in sub if r["ok"])
            print(f"  {label}：{hit}/{len(sub)}（{hit / len(sub):.0%}）")
        print("  注意：留出组在建卡时已被人工修正过规则，不是盲测；")
        print("        它检查的是「规则是否只对老卡有效」，盲测只能用未建卡的新材料。")

    print()
    print(f"{'真值':<12}{'预测':<12}{'结果':<6}{'分数':<6}{'次优':<12}文件")
    for r in rows:
        flag = "OK " if r["ok"] else "MISS"
        print(f"{r['true']:<12}{str(r['pred']):<12}{flag:<6}{r['score']:<6}"
              f"{str(r['runner']):<12}{r['file']}")
    if any(not r["ok"] for r in rows):
        print("\n未命中明细：")
        for r in rows:
            if not r["ok"]:
                print(f"  {r['file']}: 真值 {r['true']} → 预测 {r['pred']}（{r['decision']}，{r['reason']}）")

    out = REPORTS / "backtest.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"holdout": holdout_src, "rows": rows},
                              ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n明细：{out.relative_to(ROOT)}")
    return 0


# ------------------------------------------------------------------ 边界审查
# 审查不重判类型，只回答一个问题：这条结论离"机器能负责的范围"有多远。
# 四类边界：结构（台账自洽）、判型（分数离门槛多近）、抽取（是不是一个对象）、
# 证据（专名资格是否只靠一条弱证据）。

COMPOUND_AFTER = "腿背头面脚臂架板盖柄座刃尖沿口底足壁身弩炮"
LEFT_RESIDUE = ("如", "即", "像", "并", "还需", "经过", "仍需", "再经", "以及", "就是")
PHRASE_HINT = re.compile(r"(还需|需要|经过|用于|作为|包括|采用|使用|并维护|而|就是|使得)")


def _norm(s):
    return re.sub(r"[（(][^）)]*[）)]", "", s or "").strip()


def _fig_captions(lines):
    """图号 → 图注行号与图注文字。图注指名，才是强图证。"""
    cap = {}
    for i, ln in enumerate(lines, 1):
        m = re.match(r"^\s*图\s?(\d+\.\d+)\s*[：:]\s*(.*)$", ln)
        if m:
            cap["图" + m.group(1)] = (i, m.group(2))
    return cap


def audit_boundary(workdir_rel):
    path = wpath(workdir_rel, "triage.yml")
    if not path.exists():
        print(f"缺少 {path.relative_to(ROOT)}；先跑 adapt.py triage", file=sys.stderr)
        return 1
    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    items = doc.get("items") or []
    meta = doc.get("meta") or {}
    rules = load_rules()
    cfg = rules["scoring"]
    lines = read_source(ROOT / meta["source"])
    caps = _fig_captions(lines)
    live = [it for it in items if it.get("status") not in ("reject", "merge")]

    out = []
    A = []   # 结构
    B = []   # 判型
    C = []   # 抽取
    D = []   # 证据
    E = []   # 同指
    F = []   # 可达性

    # A 台账结构
    ids = Counter(it.get("id") for it in items)
    dups = {k: v for k, v in ids.items() if v > 1}
    if dups:
        for k, v in dups.items():
            who = "、".join(it["surface"] for it in items if it.get("id") == k)
            A.append(f"id **{k}** 被 {v} 条共用：{who}。引用该 id 的地方无法唯一定位。")
    nums = sorted(int(k[1:]) for k in ids if re.fullmatch(r"C\d+", str(k)))
    if nums:
        gaps = [n for n in range(1, max(nums) + 1) if n not in nums]
        if gaps:
            A.append(f"id 序列缺号 {len(gaps)} 个：{[f'C{n:03d}' for n in gaps][:8]}。")
        if max(nums) != len(set(nums)):
            A.append(f"最大 id C{max(nums):03d} 与唯一条数 {len(set(nums))} 不等，编号已不可信。")
    if meta.get("total") != len(items):
        A.append(f"meta.total={meta.get('total')} 与实有 {len(items)} 条不符。")
    for it in items:
        if it.get("status") == "reject" and not str(it.get("reason") or "").strip():
            A.append(f"「{it['surface']}」reject 但没写 reason，下次会重提。")
        if it.get("status") == "merge" and not str(it.get("merged_into") or "").strip():
            A.append(f"「{it['surface']}」merge 但没填 merged_into。")

    # B 判型边界
    for it in items:
        if it.get("proposal") == "accept" and it.get("score") == cfg["min_score"]:
            B.append(f"「{it['surface']}」({it['type']}) 分数 {it['score']} 正好等于门槛 "
                     f"{cfg['min_score']}：再少一个信号就成 reject。")
    for it in items:
        if it.get("proposal") == "accept" and it.get("confidence") == "medium":
            B.append(f"「{it['surface']}」({it['type']}) 置信 medium、分数 {it['score']}："
                     f"与次优差距不足以抵御一次误判。")
    persons = [it for it in items if it.get("type") == "person"]
    frag = [it for it in persons if it.get("proposal") == "hold"
            and "person_identity" in str(it.get("reason") or "")]
    if frag:
        B.append(f"{len(frag)} 条抽取片段落进 person 兜底桶（" +
                 "、".join(f"「{x['surface']}」" for x in frag) +
                 "）：人名形态给任何 2–12 汉字片段 3 分，加上一条上下文就到门槛。")

    # C 抽取边界
    junk = set()
    for it in live:
        s = it["surface"]
        for ln in it.get("lines") or []:
            text = lines[ln - 1] if 0 <= ln - 1 < len(lines) else ""
            pos = text.find(s)
            if pos < 0:
                continue
            after = text[pos + len(s):pos + len(s) + 1]
            if after and after in COMPOUND_AFTER:
                C.append(f"「{s}」在 L{ln} 的后一字是「{after}」——后缀落在复合词内部"
                         f"（{s}{after}），不是一个独立对象。")
                junk.add(s)
                break
        if s.startswith(LEFT_RESIDUE):
            C.append(f"「{s}」左端残留连接词（{s[:3]}…），是句子片段不是专名。")
            junk.add(s)
        elif PHRASE_HINT.search(s):
            C.append(f"「{s}」含短语动词「{PHRASE_HINT.search(s).group(0)}」，是半个句子。")
            junk.add(s)
        elif len(s) > 10 and "（" not in s:
            C.append(f"「{s}」长 {len(s)} 字且无括注，左端可能带类名前缀，需回看原文。")

    # D 证据边界
    fig = {}
    for it in items:
        for f in it.get("figures") or []:
            fig.setdefault(f, []).append(it)
    for f, who in fig.items():
        if len(who) > 1:
            cap_text = caps[f][1] if f in caps else ""
            both = all(_norm(x["surface"]) in cap_text or x["surface"] in cap_text for x in who)
            D.append(f"{f} 同时挂给 {len(who)} 条：" +
                     "、".join(f"「{x['surface']}」" for x in who) +
                     ("。图注同时指名两者，属共享图证（卡内须注明同一图版）。" if both
                      else "。一图多挂时它不再是各自的独立证据。"))
    for it in items:
        for f in it.get("figures") or []:
            if f not in caps:
                D.append(f"「{it['surface']}」引 {f}，但全文没有该图号的图注行。")
                continue
            cap_no, cap_text = caps[f]
            if _norm(it["surface"]) not in cap_text and it["surface"] not in cap_text:
                single = len(it.get("lines") or []) == 1 and not it.get("density")
                D.append(f"「{it['surface']}」的图证 {f} 出自 L{cap_no} 图注「{cap_text[:24]}」，"
                         f"图注未指名它——弱图证" + ("，且这是它唯一的专名证据。" if single else "。"))
            # 中文图号惯常后置（"…（capitalis rustica，图3.07）"）。
            # 距离法左右对称地比远近，于是图号之后紧邻的对象也会被绑上——
            # 而它只是"图号后面那句话里提到的东西"。
            for ln in it.get("lines") or []:
                text = lines[ln - 1] if 0 <= ln - 1 < len(lines) else ""
                pos_name, pos_fig = text.find(it["surface"]), text.find(f)
                if pos_name < 0 or pos_fig < 0 or ln == cap_no:
                    continue
                if pos_name > pos_fig and pos_name - pos_fig <= 40:
                    D.append(f"{f} 在 L{ln} 位于「{it['surface']}」之前 {pos_name - pos_fig} 字处："
                             f"绑定方向可疑，它更像「图号之后提到的东西」，不是图所画的东西。")

    # E 同指边界
    # 只做两件机器真能做的：字符串包含、共享末二字。
    # 「A（外文）是…B」这种同位说明属语义判断——L76 的
    # 克罗斯比·加勒特头盔 / 青铜阅兵头盔就是同一件，机器只能靠"同尾"给线索。
    seen = set()
    pool = [it for it in items if it.get("status") != "reject"]

    for i, a in enumerate(pool):
        for b in pool[i + 1:]:
            if a["type"] != b["type"] or a["surface"] in junk or b["surface"] in junk:
                continue
            if a["type"] == "publication":
                continue    # 书名号里是标题，标题含标题不代表同物
            na, nb = _norm(a["surface"]), _norm(b["surface"])
            if len(na) < 2 or len(nb) < 2:
                continue
            key = tuple(sorted((a["id"], b["id"])))
            if key in seen:
                continue
            done = a.get("status") == "merge" or b.get("status") == "merge"
            # 「已分建」也是处置：两条各自成卡、且卡不同，就是人判了「非同物」。
            # 1.3.5 补——此前只认 merge，把已建成的成对卡当未处置，E 组虚高。
            split = (a.get("card") and b.get("card") and a["card"] != b["card"]
                     and a.get("status") == "build" and b.get("status") == "build")
            tag = ("已由人合并。" if done
                   else f"已分建两卡（{a['card']} / {b['card']}），按非同物处置。"
                   if split else "**尚未处置**。")
            if na in nb or nb in na:
                seen.add(key)
                E.append(f"「{a['surface']}」与「{b['surface']}」是包含关系（同为 {a['type']}）。" + tag)
            elif (na[-2:] == nb[-2:] and na[-2:] not in ("文化", "文明")
                  and set(a.get("lines") or []) & set(b.get("lines") or [])):
                seen.add(key)
                E.append(f"「{a['surface']}」与「{b['surface']}」共用末二字「{na[-2:]}」且同段出现"
                         f"（同为 {a['type']}）：同词族，需人判是同一对象还是不同对象。" + tag)

    # F 类型可达性
    # 缺件从 candidates.json 读：reason 是给人看的散文，missing 才是机器的事实。
    cj = {}
    cfile = wpath(workdir_rel, "candidates.json")
    if cfile.exists():
        for c in json.loads(cfile.read_text(encoding="utf-8")).get("candidates") or []:
            cj[c["surface"]] = c
    entries = {k for k, _, _ in EXTRACT_RULES}
    for t in rules["types"]:
        if t["id"] not in entries:
            F.append(f"**{t['id']}**（{t['name_zh']}）有判据、无抽取入口："
                     f"候选池里永远不会出现它，采纳数必然为 0。这不是判错，是抽不到。")
    acc = Counter(it.get("type") for it in items if it.get("proposal") == "accept")
    cand = Counter(it.get("type") for it in items if it.get("proposal") != "reject")
    for t in rules["types"]:
        tid = t["id"]
        if cand.get(tid, 0) == 0 or acc.get(tid, 0) > 0:
            continue
        miss = Counter()
        for it in items:
            c = cj.get(it["surface"])
            if it.get("type") != tid or not c or c["decision"] != "hold":
                continue
            for m in c["evidence"]["missing"]:
                miss[m] += 1
        F.append(f"{tid}：候选 {cand[tid]} 条，采纳 0 条。缺件 " +
                 "、".join(f"{k}×{v}" for k, v in miss.most_common()) +
                 "。该类在当前材料里不可达，或不可达的原因是词表而非证据。")

    # 输出
    md = [f"# 边界审查 · {workdir_rel}", "",
          f"- 材料：`{meta.get('source')}`",
          f"- 判据：`01-rules/type-rules.yml` v{meta.get('rules_version')}",
          f"- 台账：{len(items)} 条（采纳 {acc.total()}）", "",
          "> 本文由 `05-scripts/adapt.py audit` 生成。它不重判类型，只标出每条结论离机器能负责的边界有多远。",
          ""]
    secs = [("A. 台账结构", A, "这些不是判断分歧，是数据坏了。"),
            ("B. 判型边界", B, "分数离门槛多近——近到一次改写就会翻面。"),
            ("C. 抽取边界", C, "后缀锚点在复合词内部命中，或左端从句没切干净。"),
            ("D. 证据边界", D, "专名资格建立在哪张图上，那张图是否真的指名它。"),
            ("E. 同指边界", E, "机器只能按字符串去重；同指同物的判定必须人做。"),
            ("F. 类型可达性", F, "某类型 0 采纳，是判据错，还是根本抽不到。")]
    for title, rows, note in secs:
        md += [f"## {title}（{len(rows)}）", "", note, ""]
        md += [f"- {r}" for r in rows] or ["- 无。"]
        md += [""]
    path_out = wpath(workdir_rel, "boundary-audit.md")
    path_out.write_text("\n".join(md), encoding="utf-8")

    print(f"边界审查 · {workdir_rel}（{len(items)} 条）")
    for title, rows, _ in secs:
        print(f"  {title}: {len(rows)}")
    if A:
        print("\n结构问题（优先）：")
        for r in A:
            print("  - " + re.sub(r"\*\*", "", r))
    print(f"\n报告：{path_out.relative_to(ROOT)}")
    return 0 if not A else 1


def main():
    ap = argparse.ArgumentParser(description="my-agent 类型适配器")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("run", help="抽取 + 判定 + 生成报告")
    p.add_argument("--source", required=True)
    p.add_argument("--domain", default="world-design-history")
    p.add_argument("--workdir", default=None)
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("extract", help="只抽候选")
    p.add_argument("--source", required=True)
    p.set_defaults(func=cmd_extract)

    p = sub.add_parser("triage", help="生成或回读人工复核台账")
    p.add_argument("--workdir", required=True)
    p.add_argument("--check", action="store_true", help="回读台账并出建卡队列")
    p.set_defaults(func=cmd_triage)

    p = sub.add_parser("skeleton", help="按 build 队列批量生成卡片骨架")
    p.add_argument("--workdir", default=None)
    p.add_argument("--status", default="build", choices=list(TRIAGE_STATUS))
    p.add_argument("--candidates", default=None)
    p.add_argument("--slug", default=None)
    p.add_argument("--out", default=None)
    p.set_defaults(func=cmd_skeleton)

    p = sub.add_parser("audit", help="边界审查：结构 / 判型 / 抽取 / 证据 / 同指 / 可达性")
    p.add_argument("--workdir", required=True)
    p.set_defaults(func=cmd_audit)

    p = sub.add_parser("backtest", help="用已有卡回归测试判据")
    p.add_argument("--all", action="store_true")
    p.add_argument("--holdout", default=None,
                   help="排除该工作包里已建卡的候选，报留出集准确率")
    p.set_defaults(func=cmd_backtest)

    args = ap.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
