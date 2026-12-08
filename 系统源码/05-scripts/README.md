# 脚本（一个脚本一件事）

> **目录导航**：本目录共 240 个 `.py`，看着多，其实日常只用**38 个无下划线前缀的核心工具**（下表），其余 202 个是章级批处理历史记录。完整分类见仓库根 [仓库结构说明.md](../../仓库结构说明.md) 第五节；本目录的快速分类：
>
> | 类别 | 数量 | 命名 | 是否需关注 |
> |---|---:|---|---|
> | 核心工具 | 38 | 无下划线前缀（下表 + 构建/迁移脚本） | ✅ 日常只用这些 |
> | 章级批次 | 109 | `_chNN_wN.py`（第 NN 章第 N 批） | ❌ 历史构建记录 |
> | 章级返工 | 66 | `_chNN_re_*.py` | ❌ 历史构建记录 |
> | 章级其他 | 19 | `_chNN_*.py`（dupcheck/reviews 等） | ❌ 历史构建记录 |
> | 辅助 | 8 | `_` 开头、非章级 | △ 按需 |
>
> 章级脚本（`_chNN_*` 共 194 个）是把每章原文转成卡片的一次性批次脚本，保留只为复核"数据怎么变成现在这样"，**不参与**日常操作。

## 核心工具一览

| 脚本 | 命令 | 做什么 | 写盘 |
|---|---|---|---|
| `validate.py` | `python 05-scripts/validate.py` | 格式、受控表、domain/range、证据 9 列 | 否 |
| `status.py` | `status.py [--fix\|--check\|--strict]` | 状态派生：陈述→证据→字段→整卡取最低 | `--fix` 时回写 |
| `index.py` | `index.py [--check]` | `units/_index.json` | 是 |
| `graph.py` | `graph.py` | `relations.json` / `graph.json` / `graph.html`；正反归一、去重、门禁标记 | 是 |
| `structure_build.py` | `structure_build.py` | `structure/_index.json`（五层） | 是 |
| `check_pipeline.py` | `check_pipeline.py [--semantic\|--transcription]` | 统一只读检查：派生是否过期、悬空、准入 | 否 |
| `semantic_review.py` | `semantic_review.py` | 判读覆盖率、失效引用 | 否 |
| `verify_fullmd.py` | `verify_fullmd.py` | 转写覆盖与收尾（对照 registry 登记） | 否 |
| `adapt.py` | `extract/run/backtest/triage/skeleton/audit` | **候选提案器**：抽取、判型提案、台账、边界审查 | 只写 `04-processing/` |
| `migrate_1_3_0.py` | `--dry-run` / `--apply` | 1.3.0 一次性迁移（14 项元数据、五节、9 列证据、层级外移） | `--apply` 时 |
| `fix_1_3_0.py` | — | 迁移后对齐（子类改名、关系标签、参见去重） | 是 |
| `rebuild_evidence_quotes.py` | `[--dry-run]` | 引文改为「含被引对象那一句」，标 `quote_unmatched` | 是 |
| `import-review.py` | — | 从 review.md 导入人工裁定 | 是 |
| `migrate_subtypes_1_3_1.py` | `--dry-run` / `--apply` | 1.3.1 子类表归一（以 `01-sub-types.md` 为准重建 yml，11 张卡归位） | `--apply` 时 |
| `fix_source_docids.py` | `--dry-run` / `--apply` | 16 条 doc_id 按 citation 归位，补登 5 个来源 | `--apply` 时 |
| `audit_reading.py` | `--workdir <批次> [--inventory <yml>]` | 机器提案 vs 人工阅读清单对账：精确率/召回/判型分歧/漏抽构成 | 否 |
| `ruling_ch02.py` | `--apply` | 第 2 章裁定重建台账（可重跑，幂等） | `--apply` 时 |
| `test_*.py` | `python -m unittest discover -s 05-scripts -q` | 6 个测试、50 个用例：派生/证据/谓词/子类双源/来源口径/索引新鲜度 | 否 |

## 脚本边界（手册第十四节）

> 只校验、汇总、导出待核材料；**不判类型、不判关系方向、不判知识结构、不自动补写引文。**

`adapt.py` 是本库唯一逼近这条边界的脚本：它出**类型提案**，列名 `proposal`。
它的存在理由（81 个候选纯人工判要逐条读）成立，但它**不是判决**：
`triage.yml` 的 `status` 才是，且必须有人的准入四问记录。

## 一次性脚本不删

`migrate_1_3_0.py` / `fix_1_3_0.py` / `rebuild_evidence_quotes.py` /
`migrate_subtypes_1_3_1.py` / `fix_source_docids.py` / `ruling_ch02.py` 留在库里；
`patches/extractor-1.4.0-trial.diff` 是一次试验补丁（未采用，见 01-evolution §1.3.3），因为
它们记录了"数据是怎么变成现在这样的"。删掉它们，`01-evolution.md` 里的说明就无从复核。

## 图谱生成器的三个版本（勿误用）

知识图谱的做法迭代过三轮，三个脚本都在库里，但**当前有效的是 `build_graph_net.py`**：

| 脚本 | 状态 | 说明 |
|---|---|---|
| `build_graph3.py` | 历史方案 | 三层递进图（章节→类型→元），已弃用 |
| `build_graph_standalone.py` | 历史方案 | 单文件核心关系网（28 节点），已被取代 |
| **`build_graph_net.py`** | ✅ **当前使用** | 银白星云交互图谱，从权威模板 `_graph_template.html` 复制到根 `知识图谱.html` 与 `docs/knowledge-graph.html` |

`build_site.py` 只调用 `build_graph_net.py`。前两个保留作迭代留痕，日常不要运行——运行会覆盖当前图谱为旧版。
