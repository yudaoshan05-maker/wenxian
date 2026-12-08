# -*- coding: utf-8 -*-
"""按任务语义重组仓库根目录，生成可读门面层（不改动系统数据本体）。

目标根目录：
  README.md · 知识图谱.html · 01-章节报告/ · 02-质量审计/ · 知识元/
  建设报告/ · docs/（Pages 源）· 系统源码/（原 01-rules…06-ui-preview）
"""
import json, re, shutil, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC_BOOK = Path(r'C:\Users\xue\Desktop\知识库\my-agent\02-sources\margolin-world-design-history')
REPORTS = ROOT / '系统源码' / '04-processing' / 'reports'
SITE = 'https://yudaoshan05-maker.github.io/world-design-history/'

# ---------- 1. 章名（从本机原文前 40 行逐字提取，取不到就不编造） ----------
def chapter_title(n):
    f = SRC_BOOK / ('ch%02d' % n) / 'original.md'
    if not f.exists():
        return ''
    for enc in ('utf-8', 'gbk'):
        try:
            head = '\n'.join(f.read_text(encoding=enc).splitlines()[:40])
            break
        except (UnicodeDecodeError, UnicodeError):
            head = ''
    m = re.search(r'第\s*\d+\s*章\s*([^\n\r]{2,40})', head)
    if not m:
        return ''
    t = m.group(1).strip()
    t = re.split(r'[（(]|\s{2,}|##', t)[0].strip(' 　:：-')
    return t[:28]

TITLES = {n: chapter_title(n) for n in range(1, 24)}
print('titles:', {k: v for k, v in TITLES.items() if v})

# ---------- 2. 图谱数据（只读） ----------
raw = (ROOT / 'docs' / 'data' / 'graph-data.js').read_text(encoding='utf-8')
G = json.loads(raw[len('window.GRAPH='):].rstrip().rstrip(';'))
NODES, TYPES = G['nodes'], G['types']

def esc(s):
    return str(s or '').replace('|', '\\|').replace('\n', ' ')

# ---------- 3. 知识元/ ：按章分组清单 ----------
ku = ROOT / '知识元'
ku.mkdir(exist_ok=True)
by_ch = collections.defaultdict(list)
for n in NODES:
    chs = n.get('ch') or ['未标章节']
    for c in chs[:1]:                      # 主章节归属，跨章另在卡片内登记
        by_ch[c].append(n)

ku_rows = []
for n in range(1, 24):
    key = 'ch%02d' % n
    label = '第%02d章' % n + (('·' + TITLES[n]) if TITLES.get(n) else '')
    d = ku / label
    d.mkdir(exist_ok=True)
    items = sorted(by_ch.get(key, []), key=lambda x: (-x.get('d', 0), x['t']))
    lines = ['# %s · 知识元清单' % label, '',
             '本章共 **%d** 条知识元，来自 `系统源码/03-knowledge/units/`。'
             '点标题可打开在线单元页（含知识元正文、逐字证据表与关联关系）。' % len(items), '',
             '| 知识元 | 类型 | 子类型 | 证据行 | 关联数 | 单元页 |', '|---|---|---|---:|---:|---|']
    for x in items:
        u = x.get('u') or ''
        url = SITE + u if u else ''
        link = '[打开](%s)' % url if url else '—'
        lines.append('| %s | %s | %s | %d | %d | %s |' % (
            esc(x['t']), esc(TYPES.get(x['ty'], {}).get('zh', x['ty'])),
            esc(x.get('st') or '—'), x.get('ev', 0), x.get('d', 0), link))
    (d / '知识元清单.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    ku_rows.append((label, len(items)))

misc = by_ch.get('未标章节', [])
ku_index = ['# 知识元 · 4018 条', '',
            '按 **章 → 知识元** 组织，与 `01-章节报告/` 一一对应。'
            '原始卡片、证据表、关系数据保留在 `系统源码/03-knowledge/`，此处为可浏览的索引层。', '',
            '## 按章节', '', '| 章节 | 知识元数 | 清单 |', '|---|---:|---|']
for label, cnt in ku_rows:
    ku_index.append('| %s | %d | [知识元清单.md](%s/知识元清单.md) |' % (label, cnt, label))
ku_index += ['| 未标章节 | %d | 见在线索引 |' % len(misc), '',
             '## 按 15 类实体', '', '| 类型 | 数量 |', '|---|---:|']
for k, v in sorted(TYPES.items(), key=lambda x: -x[1]['count']):
    ku_index.append('| %s（`%s`） | %d |' % (v['zh'], k, v['count']))
ku_index += ['', '> 在线可筛选索引：%sknowledge/' % SITE]
(ku / 'README.md').write_text('\n'.join(ku_index) + '\n', encoding='utf-8')

# ---------- 4. 01-章节报告/ ：每章一个文件夹 ----------
cr = ROOT / '01-章节报告'
cr.mkdir(exist_ok=True)
all_rep = sorted(p for p in REPORTS.iterdir() if p.is_file())
chapter_files = collections.defaultdict(list)
for p in all_rep:
    m = re.match(r'(?:ch|ch\d\d-re-)?(\d{2})', p.name)
    if not m:
        m = re.match(r'ch(\d{2})', p.name)
    if m and 1 <= int(m.group(1)) <= 23:
        chapter_files[int(m.group(1))].append(p)
# 兜底：文件名形如 chNN-*.md
for p in all_rep:
    m = re.match(r'ch(\d{2})', p.name)
    if m and 1 <= int(m.group(1)) <= 23 and p not in chapter_files[int(m.group(1))]:
        chapter_files[int(m.group(1))].append(p)

cr_rows = []
for n in range(1, 24):
    label = '第%02d章' % n + (('·' + TITLES[n]) if TITLES.get(n) else '')
    d = cr / label
    d.mkdir(exist_ok=True)
    files = [p for p in chapter_files.get(n, []) if p.suffix in ('.md', '.txt', '.json')]
    for p in files:
        shutil.copy2(p, d / p.name)
    cnt = len(by_ch.get('ch%02d' % n, []))
    body = ['# %s · 章节报告' % label, '',
            '- 章号：`ch%02d`' % n,
            '- 知识元：**%d** 条（清单见 [../../知识元/%s/知识元清单.md](../../知识元/%s/知识元清单.md)）' % (cnt, label, label),
            '- 精读与复核材料：**%d** 份（本目录）' % len(files),
            '- 状态：%s' % ('已完成四步精读并落盘' if n <= 23 else '未精读'), '',
            '## 本目录文件', '']
    body += ['| 文件 | 内容 |', '|---|---|'] if files else []
    kind = lambda name: ('精读报告' if 'close-reading' in name else
                         '证据缺口' if 'evidence-gaps' in name else
                         '类型边界审查' if 'boundary-review' in name else
                         '字段适配' if 'field-adaptation' in name else
                         '人工复核表' if 'review-sheet' in name else '复核材料')
    for p in files:
        body.append('| [%s](%s) | %s |' % (p.name, p.name, kind(p.name)))
    body += ['', '> 原始台账同时保留在 `../02-质量审计/`；规则与判定口径见 `../系统源码/01-rules/`。']
    (d / 'README.md').write_text('\n'.join(body) + '\n', encoding='utf-8')
    cr_rows.append((label, cnt, len(files)))

cr_index = ['# 01 · 章节报告（ch01—ch23）', '',
            '按章组织的精读、复核与字段适配材料。每章一个文件夹，索引见各章 `README.md`。', '',
            '| 章节 | 知识元 | 报告份数 |', '|---|---:|---:|']
for label, cnt, nf in cr_rows:
    cr_index.append('| [%s](%s/README.md) | %d | %d |' % (label, label, cnt, nf))
cr_index += ['', '未精读章节：ch24—ch37（语料已入库，见 `系统源码/02-sources/SOURCE-MANIFEST.md`）。']
(cr / 'README.md').write_text('\n'.join(cr_index) + '\n', encoding='utf-8')

# ---------- 5. 02-质量审计/ ----------
qa = ROOT / '02-质量审计'
groups = {
    '01-逐字校验与查重': lambda s: ('backtest' in s or '_type-field-audit' in s or s == 'README-batches.md'),
    '02-类型边界审查': lambda s: ('boundary-review' in s or 'field-adaptation' in s),
    '03-证据缺口': lambda s: 'evidence-gaps' in s,
    '04-人工复核表': lambda s: 'review-sheet' in s,
    '05-跳过与欠账登记': lambda s: (s.startswith('_skip') or s.startswith('_index') or s.startswith('_superseded')),
}
qa_rows = []
for g, pred in groups.items():
    d = qa / g
    d.mkdir(parents=True, exist_ok=True)
    fs = [p for p in all_rep if pred(p.name)]
    for p in fs:
        shutil.copy2(p, d / p.name)
    qa_rows.append((g, len(fs)))
qa_index = ['# 02 · 质量审计', '',
            '知识库的可复核性台账：逐字门禁、查重、类型边界、证据缺口与人工复核。'
            '规则口径见 `../系统源码/01-rules/`，执行脚本见 `../系统源码/05-scripts/`。', '',
            '| 分类 | 文件数 | 说明 |', '|---|---:|---|']
desc = {
    '01-逐字校验与查重': 'verify_quotes / dupcheck 的回测、类型字段审计与批次说明',
    '02-类型边界审查': '各章类型边界判定与受控字段适配记录',
    '03-证据缺口': '证面不足、判为 partial/pending 的登记',
    '04-人工复核表': '人工逐条复核的工作表',
    '05-跳过与欠账登记': '_skip-log、索引与历史替代版本，已如实登记的欠账',
}
for g, c in qa_rows:
    qa_index.append('| [%s](%s/) | %d | %s |' % (g, g, c, desc[g]))
qa_index += ['', '## 机器校验基线', '',
             '`cd 系统源码 && PYTHONPATH=05-scripts python 05-scripts/validate.py` → 错误 3 · 警告 5，',
             '均为已登记欠账（`beggarstaff-brothers` 历史撞名 + 书目级空证据表），详见建设报告 4.4、4.6。']
(qa / 'README.md').write_text('\n'.join(qa_index) + '\n', encoding='utf-8')

# ---------- 6. 系统源码/ 说明（目录移动由 git mv 在 shell 完成） ----------
sysd = ROOT / '系统源码'
sysd.mkdir(exist_ok=True)
(sysd / 'README.md').write_text('''# 系统源码 · 技术底座

这里是知识蒸馏系统的**原始工程目录**，按《知识蒸馏系统搭建手册》的编号契约组织；
上层 `01-章节报告/`、`02-质量审计/`、`知识元/` 是从这里派生的可浏览门面。
完整目录树与数据流见仓库根 `仓库结构说明.md`，每个子目录内也有各自的 `README.md`。

| 目录 | 内容 | 说明 |
|---|---|---|
| `01-rules/` | 15 类实体判定树、受控子类型/字段表、44 个谓词、边界与流程 | `README.md` |
| `02-sources/` | 来源登记 `registry.yml`；37 章语料目录占位与行数清单（正文不公开） | `README.md` |
| `03-knowledge/` | 4018 张卡片 `units/`、4019 份证据表（4013 含 10269 条证据行）、`relations.json`、`graph.json`、262 行关系表 `graph.html` | `README.md` |
| `04-processing/` | 分类账 `catalog/`、池 `pools/`、精读与核验报告 `reports/` + 历史留痕目录 | `README.md` |
| `05-scripts/` | 240 个脚本：38 核心工具 + 194 章级批次/返工脚本（后者仅历史留痕） | `README.md` |
| `06-ui-preview/` | 静态原型 | `README.md` |
| `AGENTS.md` | 项目代理约定 | — |

所有命令都**在本目录内执行**（脚本使用 `03-knowledge/...` 等相对路径）：

```bash
cd 系统源码
find 03-knowledge/units -name "*.md" | wc -l                 # 4018
grep -rh "^| evd-" 03-knowledge/evidence/ | wc -l            # 10269
PYTHONPATH=05-scripts python 05-scripts/graph.py             # 重建关系与图数据
PYTHONPATH=05-scripts python 05-scripts/validate.py          # 全库校验
python 05-scripts/build_site.py                              # 重建 ../docs/ 在线站点
python 05-scripts/build_graph_net.py                         # 重建根目录 ../知识图谱.html（不规则星图云）
```

> `verify_quotes.py` 等逐字门禁需要本地 `chNN/original.md`，放置方式见 `02-sources/README.md`。
''', encoding='utf-8')

print('OK  知识元章节=%d  章节报告章节=%d  质量审计分组=%d' % (len(ku_rows), len(cr_rows), len(qa_rows)))
