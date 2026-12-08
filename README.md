# 《设计史论》专题知识库 · 建设报告

**仓库**：https://github.com/yudaoshan05-maker/world-design-history
**在线站点**：https://yudaoshan05-maker.github.io/world-design-history/
**交互知识图谱**：https://yudaoshan05-maker.github.io/world-design-history/knowledge-graph.html
**数据快照 Commit**：`90d3375`　|　**数据日期**：2026-12-08　|　**课程**：研究生《设计史论》· 任务一（40 分）

> 范围：马格林《世界设计史》中译本 ch01—ch23 的知识元化。ch24—ch37 语料已入库但未精读，不计入任何成果数字。

---

## 一、这个仓库怎么逛

根目录只放**按任务语义组织**的 9 项，技术工程目录统一收在 `系统源码/`。**目录树、各层职责、数据流向、脚本分类的完整导览见 [仓库结构说明.md](仓库结构说明.md)。**

| 打开 | 内容 |
|---|---|
| **[仓库结构说明.md](仓库结构说明.md)** | **目录导览**：一眼看懂的目录树、每层职责、数据怎么流动、门面与源的关系、240 个脚本怎么找 |
| **[知识图谱.html](知识图谱.html)** | **不规则星图式交互图谱**：384 个有关系节点呈无边界云状散布、按类型着色的彩线；悬停预览、点击看邻居、拖节点松手回弹、拖画布、缩放 |
| [01-章节报告/](01-章节报告/) | ch01—ch23，每章一个文件夹（按原书章名），含精读、复核、字段适配材料与 `README.md` 索引 |
| [02-质量审计/](02-质量审计/) | 5 类台账：逐字校验与查重 / 类型边界审查 / 证据缺口 / 人工复核表 / 跳过与欠账登记 |
| [知识元/](知识元/) | **4018 条知识元**，按 23 章分组，每章一份 `知识元清单.md`（标题 / 类型 / 证据行 / 关联数 / 在线单元页链接） |
| [建设报告/](建设报告/) | 任务一报告 Word 正式稿 + md 备份 + 3 张 300 dpi 插图 + 绘图脚本 |
| [docs/](docs/) | GitHub Pages 在线站点源文件（交互图谱、统计图表、索引、4018 个单元页、报告在线版） |
| [系统源码/](系统源码/) | 知识蒸馏系统原始工程：`01-rules` 规则、`02-sources` 来源、`03-knowledge` 卡片与证据、`04-processing` 台账、`05-scripts` 脚本、`06-ui-preview` |
| [README.md](README.md) | 本文件 |

`01-章节报告/`、`02-质量审计/`、`知识元/` 是从 `系统源码/` **派生出来的可浏览门面**；原始数据只有一份，不重复存放。每个目录内部也各有一份 `README.md` 说明本目录内容与来源，逐层可查。

---

## 二、规模（截至 2026-12-08）

| 指标 | 数值 | 复核位置 |
|---|---:|---|
| 知识元 | **4018** 个卡片文件 / 4017 唯一 slug | `系统源码/03-knowledge/units/` |
| 逐字证据行 | **10269** 条（9 列，含 `chNN L行号`） | `系统源码/03-knowledge/evidence/` |
| 知识关系 | **262** 条边（supported 3 / pending 259） | `系统源码/03-knowledge/relations.json`、`graph.json` |
| 图谱结构 | 4018 节点 · 384 个有边节点 · 130 个连通分量 · 最大分量 28 节点 29 边 | `docs/data/graph-data.js` |
| 分类体系 | **15** 类实体 + 受控子类型 + 受控字段组 | `系统源码/01-rules/type-rules.yml` |
| 关系谓词 | **44** 个正向谓词（+ 反向），分 11 组 | `系统源码/01-rules/predicates.yml` |
| 已精读章节 | **23** 章（ch01—ch23） | `01-章节报告/` |
| 在线页面 | 4026 个 HTML（8 个入口页 + 4018 个单元页） | `docs/` |
| 机器校验基线 | 错误 3 · 警告 5（均为已登记欠账） | `cd 系统源码 && python 05-scripts/validate.py` |

---

## 三、在线入口（GitHub Pages）

站点地址 **https://yudaoshan05-maker.github.io/world-design-history/** ，由 `docs/` 发布，纯静态、无外部依赖。

| 入口 | 地址 | 内容 |
|---|---|---|
| 知识库首页 | https://yudaoshan05-maker.github.io/world-design-history/ | 规模看板、在线入口、3 张统计图 |
| **知识图谱** | https://yudaoshan05-maker.github.io/world-design-history/knowledge-graph.html | **可交互**：4018 节点 / 262 边不规则星图云，无边界、悬停预览、拖拽回弹、缩放、点击看关联 |
| 统计图表 | https://yudaoshan05-maker.github.io/world-design-history/charts.html | 3 张 300 dpi 图 + 类型分布 / 章节密度 |
| 知识元索引 | https://yudaoshan05-maker.github.io/world-design-history/knowledge/ | 4018 条，按类型 / 章节 / 子类型筛选 |
| 概念表 | https://yudaoshan05-maker.github.io/world-design-history/concept-table.html | concept 类 773 条 |
| 层级总览 | https://yudaoshan05-maker.github.io/world-design-history/knowledge/hierarchy/ | 15 类 → 受控子类型 → 数量 |
| 人物索引 | https://yudaoshan05-maker.github.io/world-design-history/person-index.html | person 类 1157 条 |
| 建设报告 | https://yudaoshan05-maker.github.io/world-design-history/report/ | 报告在线版 + Word 下载 |

单元页格式：`units/<类型目录>/<slug>.html`，例如
https://yudaoshan05-maker.github.io/world-design-history/units/concepts/art-deco-style.html

---

## 四、知识图谱怎么用

`知识图谱.html` 是**力导向大网式交互图谱**：默认把 384 个有关系的知识元用 Fruchterman–Reingold 力导向散布成**不规则星图云**——没有矩形、椭圆或圆形边界，也没有固定方向；彩色节点按 15 类着色、大小按关联度、枢纽节点带中文标签，262 条关系按关联节点类型着成同色系半透明彩线，并给较大的关联簇垫极淡同色底色。数据、样式、脚本与整张网的节点／连线全部内联在一个文件里，零外部依赖；即使预览面板拦截脚本，打开瞬间也能看到完整大网，不是空白骨架。

- **悬停节点** → 浮层显示名称、类型与关系数，并临时高亮它的关系邻居，移开即恢复
- **点击节点** → 该节点高亮、全部关系邻居标红、相连边加粗，右侧显示标题／类型／章节／证据行数／关系谓词；邻居可继续点击
- **按住节点拖动** → 移动该节点，连线实时跟随；**松手后像弹簧一样「咚咚」几次余振再回到原位**，甩动还会带初速度
- **按住空白处拖动** → 平移整张画布
- **滚轮** → 以鼠标为中心缩放
- **顶部类型标签** → 显示／隐藏某一类；**关系网络(384) / 全部节点(4018)** → 切换范围；**搜索框** → 输入名称回车定位

> 在 GitHub 网页上直接点 `.html` 文件会显示**源代码**（GitHub 不渲染 HTML 页面），这不是图谱坏了。请下载后双击打开，或点上面的在线交互版链接。

生成方式：`cd 系统源码 && python 05-scripts/build_graph_net.py`（只重建图谱）或 `python 05-scripts/build_site.py`（重建站点并联动图谱）。

---

## 五、复现命令

克隆后**先进入 `系统源码/`**（脚本使用 `03-knowledge/...` 等相对路径）：

```bash
cd 系统源码
find 03-knowledge/units -name "*.md" | wc -l                 # 4018
grep -rh "^| evd-" 03-knowledge/evidence/ | wc -l            # 10269
PYTHONPATH=05-scripts python 05-scripts/graph.py             # 重建 relations.json / graph.json
PYTHONPATH=05-scripts python 05-scripts/validate.py          # 错误 3 · 警告 5
python 05-scripts/build_site.py                              # 重建 ../docs/ 与 ../知识图谱.html
grep -rh "^| evd-" 03-knowledge/evidence/ | grep "装饰艺术" | wc -l   # 87（报告 4.5 实例一）
```

`verify_quotes.py` 等逐字门禁需要本地 `chNN/original.md`，放置方式见 `系统源码/02-sources/README.md`。

---

## 六、试卷四模块 → 仓库位置

| 试卷模块 | 报告章节 | 可复核文件 |
|---|---|---|
| 1 文献来源与数量 | 第一节 | `系统源码/02-sources/registry.yml`、`SOURCE-MANIFEST.md`、`01-rules/01-boundary.md` |
| 2 制作流程 | 第二节 | `系统源码/01-rules/07-pipeline.md`、`05-scripts/`、`04-processing/reports/` |
| 3 知识标准与分类体系 | 第三节 | `系统源码/01-rules/`（判定树、字段与证据规范、消歧与状态派生）、`predicates.yml` |
| 4 成果描述与有效性评估 | 第四节 | `知识图谱.html`、`docs/knowledge-graph.html`、`建设报告/figures/`（3 张 300 dpi 图）、`docs/knowledge/`、`02-质量审计/`、`05-scripts/validate.py` |

**报告主文件**：`建设报告/《设计史论》任务一_知识库建设报告.docx`；`建设报告/知识库建设报告.md` 为同源纯文本备份。

---

## 七、诚实登记的边界

- **原书正文未公开**：37 个 `chNN/original.md`（22506 行）依据 `registry.yml` 的 `rights_note`「仅作研究引用与内部知识组织，不重新发布原文」排除，公开仓库只保留目录占位、行数清单与全部逐字**短引**证据行。
- **配套课程论文未公开**：任务二论文另册提交，为避免提交前被公开索引，未随本仓库发布（本机原件保留）。
- **已知欠账**：`registry.yml` 的 `chapters` 只登记 ch01—ch09；ch18—ch23 因证据不足暂未立关系边；`validate.py` 的 3 个错误来自第 17 章 `beggarstaff-brothers` 历史撞名；ch24—ch37 未精读；主来源书目信息 `incomplete`。详见报告 4.4、4.6。
- **数据口径**：报告第 4.1 节全部数字以数据快照 `90d3375` 为准；目录重组发生在后续提交，不改变任何数据内容。
