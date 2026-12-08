# wenxian · 《设计史论》专题知识库与建设报告

**仓库地址**：https://github.com/yudaoshan05-maker/wenxian
**在线站点（GitHub Pages）**：https://yudaoshan05-maker.github.io/wenxian/
**数据快照 Commit**：`90d3375`（`90d337502ebebeecbacfedaf5a5323e54d5eb6d1`）
**数据日期**：2026-12-08　|　**课程**：研究生《设计史论》· 任务一（40 分）

本仓库是任务一的完整提交物：围绕「马格林《世界设计史》所载设计史论知识元的知识库化（ch01—ch23）」，收录知识蒸馏系统的全量规则、成品、台账与脚本、系统性建设报告、3 张 300 dpi 图谱截图，以及 GitHub Pages 在线站点（交互知识图谱 / 统计图表 / 4018 个知识元单元页）。

## 速览

| 指标 | 数值 | 复核位置 |
|---|---:|---|
| 知识元卡片 | 4018 个文件 / 4017 个唯一 slug | `03-knowledge/units/` |
| 逐字证据行 | 10269 条（9 列，附 `chNN L行号`） | `03-knowledge/evidence/` |
| 已精读章节 | 23 章（ch01—ch23）；ch24—ch37 为待处理语料 | `02-sources/SOURCE-MANIFEST.md` |
| 知识关系 | 262 条边（supported 3 / pending 259） | `03-knowledge/relations.json`、`graph.json` |
| 分类体系 | 15 类实体 + 受控子类型 + 受控字段组 | `01-rules/type-rules.yml` |
| 关系谓词 | 44 个正向谓词 + 反向，分 11 组 | `01-rules/predicates.yml` |
| 机器校验基线 | 错误 3 · 警告 5（均为已登记欠账） | `python 05-scripts/validate.py` |

## 试卷四模块 → 仓库位置

| 试卷要求的模块 | 报告章节 | 可复核的仓库文件 |
|---|---|---|
| 1 文献来源与数量 | `report/知识库建设报告.md` 第一节 | `02-sources/registry.yml`、`02-sources/margolin-world-design-history/SOURCE-MANIFEST.md`、`01-rules/01-boundary.md` |
| 2 制作流程 | 第二节 | `01-rules/07-pipeline.md`、`05-scripts/`（verify_quotes / dupcheck / relocate / render_batch / graph / validate）、`04-processing/reports/`（各章精读、复核、跳过台账） |
| 3 知识标准与分类体系 | 第三节 | `01-rules/`（15 类判定树、字段与证据规范、消歧与状态派生）、`01-rules/predicates.yml` |
| 4 成果描述与有效性评估 | 第四节 | `docs/knowledge-graph.html`（4018 节点 / 262 边交互图谱）、`docs/charts.html` + `report/figures/`（3 张 300 dpi 局部高清图）、`docs/knowledge/`（4018 个知识元索引）、`04-processing/reports/_skip-log.md`、`05-scripts/validate.py` |

**报告主文件**：`report/《设计史论》任务一_知识库建设报告.docx`（Word 正式稿，含 3 张插图）；`report/知识库建设报告.md` 为同源纯文本备份，便于检索与复核。插图源文件与绘图脚本在 `report/figures/` 与 `report/生成报告图表.py`。

## 目录（目录即契约）

```
01-rules/         规则、受控类型/字段/谓词表、边界与流程（26 份文档 + 3 份 yml）
02-sources/       来源登记 registry.yml；37 章语料目录占位与行数清单（正文不公开）
03-knowledge/     units/ 卡片 · evidence/ 证据表 · relations.json · graph.json · graph.html（262 行关系表）
04-processing/    catalog/ 分类账 · pools/ · reports/ 各章精读、核验与跳过台账
05-scripts/       全链路脚本与单元测试（含 build_site.py 站点生成）
06-ui-preview/    静态原型
docs/             GitHub Pages 站点：交互知识图谱 / 统计图表 / 索引 / 4018 个单元页；另存早期状态存档
report/           任务一建设报告 md/docx + 3 张高清图 + 绘图脚本
AGENTS.md         项目代理约定（原 course-paper/ 已移出公开仓库，见文末说明）
```

## 复现命令

克隆本仓库后在根目录执行（不含原书正文的命令均可直接跑）：

```bash
find 03-knowledge/units -name "*.md" | wc -l                    # 4018
grep -rh "^| evd-" 03-knowledge/evidence/ | wc -l              # 10269
PYTHONPATH=05-scripts python 05-scripts/graph.py               # 重建关系与图谱
PYTHONPATH=05-scripts python 05-scripts/validate.py            # 全库校验
grep -rh "^| evd-" 03-knowledge/evidence/ | grep "装饰艺术" | wc -l   # 87
python 05-scripts/build_site.py                                  # 重建在线站点（docs/）
```

`03-knowledge/graph.html` 是 `graph.py` 生成的 **262 行关系表**（表格视图，不是图形化图谱）；真正的交互式知识图谱是 `docs/knowledge-graph.html`，可通过下方在线站点访问，或本地双击打开。报告图 3 是其中最大连通分量（28 节点 / 29 边）的局部高清截图。

## 在线站点（GitHub Pages）

**https://yudaoshan05-maker.github.io/wenxian/** （由 `docs/` 发布，静态 HTML、无外部依赖）

| 入口 | 地址 | 内容 |
|---|---|---|
| 知识库首页 | https://yudaoshan05-maker.github.io/wenxian/ | 4018 / 10269 / 262 规模看板、在线入口、3 张统计图 |
| 知识图谱 | https://yudaoshan05-maker.github.io/wenxian/knowledge-graph.html | 4018 节点 / 262 边交互力导向图：15 类着色、130 个分量边框、缩放、搜索、点击查关系 |
| 统计图表 | https://yudaoshan05-maker.github.io/wenxian/charts.html | 3 张 300 dpi 图 + 类型分布、章节密度条形图 |
| 知识元索引 | https://yudaoshan05-maker.github.io/wenxian/knowledge/ | 4018 个知识元，按类型 / 章节 / 子类型筛选 |
| 概念表 | https://yudaoshan05-maker.github.io/wenxian/concept-table.html | concept 类 773 条 |
| 层级总览 | https://yudaoshan05-maker.github.io/wenxian/knowledge/hierarchy/ | 15 类 → 受控子类型 → 数量 |
| 人物索引 | https://yudaoshan05-maker.github.io/wenxian/person-index.html | person 类 1157 条 |
| 建设报告 | https://yudaoshan05-maker.github.io/wenxian/report/ | 报告在线版 + Word 下载 |

单元页格式 `units/<type>/<id>.html`，共 4018 页，每页含描述、逐字证据表与关联关系。

## 关于原书语料未随仓库公开

主来源为马格林《世界设计史》中译本 37 章 OCR 文本（本地合计 22506 行）。`02-sources/registry.yml` 的 `rights_note` 声明「仅作研究引用与内部知识组织，不重新发布原文」，故公开仓库不含 `chNN/original.md` 正文，只保留来源登记、37 章目录占位、行数清单、全部逐字**短引**证据行及其 `chNN L行号`。把本地 `original.md` 放回对应章节目录后，`verify_quotes.py` 等逐字门禁即可完整复跑。详见 `02-sources/README.md` 与报告 4.3 节。

## 提交与版本口径

- `90d3375` — 数据快照：知识库系统全量落盘（本报告第 4.1 节全部数字以此为复核基准）；
- 其后提交 — 加入 `report/`、配套课程论文与本 README，并在报告中写入上述快照哈希（提交无法包含自身哈希，故报告引用的是数据快照 commit）；
- 站点提交 — 新增 `docs/`（交互知识图谱、统计图表、索引与 4018 个单元页）、`05-scripts/build_site.py`，并在报告 4.2 / 4.3.1 与 README 中补入在线入口，同时更正 `graph.html` 为「262 行关系表」的准确表述。

## 已知欠账（报告如实登记，未包装为成果）

`registry.yml` 的 `chapters` 只登记 ch01—ch09；ch18—ch23 因证据不足暂未立关系边；`validate.py` 的 3 个错误来自第 17 章 `beggarstaff-brothers` 历史撞名；ch24—ch37 未精读；主来源书目信息 `incomplete`。详见报告 4.4、4.6 节。

## 关于配套课程论文

《稀缺的现代性：装饰艺术运动的语境、形式语言与制度遗产》（试卷论题二）的论点由本库证据共现检索生成，可作为「知识库 → 领域知识发现」的实例佐证（报告 4.5 实例二）。该论文属于任务二、需另行提交，为避免课程论文在提交前被公开仓库索引，已随仓库公开而移出，**md / docx 原件完整保留在本机桌面与工作区**，不随公开仓库发布；如需一并公开，把 `course-paper/` 放回仓库根目录并提交即可。
