# AGENTS.md · 在这个库里工作的规矩

## 一、先看规则，再动手

| 想知道 | 读 |
|---|---|
| 15 类怎么分 | `01-rules/01-taxonomy.md`、`01-boundary.md` |
| 子类能不能用 | `01-rules/01-sub-types.md` |
| 元数据 14 项 | `01-rules/02-fields.md` |
| 正文五节 | `01-rules/03-content.md` |
| 谓词 44 条 | `01-rules/predicates.yml`、`04-relations.md` |
| 证据 9 列 | `01-rules/05-evidence-record.md` |
| 状态怎么算 | `01-rules/05-status-derivation.md` |
| 流程与命令 | `01-rules/07-pipeline.md` |
| 门禁与错误码 | `01-rules/08-quality.md` |

## 二、铁律

1. **脚本不判语义**。`adapt.py` 的输出列叫 `proposal`，不是判决；`04-processing/catalog/<批次>/triage.yml`
   的 `status` 才是裁定。两者冲突以 `status` 为准。
2. **状态不手填**。改 `evidence_status` 的唯一办法是改证据与判读，然后跑 `status.py --fix`。
3. **不删，只标**。卡废 `status: superseded`；结构失撑 `dormant`；判读失效进 `_claim_history.jsonl`。
4. **一条信息只在一个层**。亲缘/师承/创作者进关系层；层级进 `structure/`；姓名形式进 `aliases`。
5. **不编造**。来源没说就写「本章未给」，不写「不详」；未知写 `未核/未载/不适用`。
6. **不为单案例开口子**。类型、子类、谓词、字段，四样都先进池，攒够同类再转正。

## 三、每次作业的固定动作

1. 先 `registry.yml` 登记来源（新来源才有这一步）。
2. `verify_fullmd.py` 查转写覆盖与收尾。
3. 阅读提炼：Agent 逐段读，判角色/类型/准入，写 `triage.yml` 与 `card-admission.yml`。
4. 建证据 9 列表，`original_quote` **逐字**，从源文摘取。
5. 写判读：`_review.yml`（行级）、`_claim_reviews.jsonl`（陈述级）。
6. `status.py --fix` 派生状态。
7. `index.py` → `graph.py` → `structure_build.py`。
8. `validate.py` → `check_pipeline.py`（要语义就加 `--semantic`）。

## 四、改完必须同步的文档

`README.md`、`01-rules/07-pipeline.md`、`01-rules/08-quality.md`，以及被改动规则自身的分则文件
与 `01-rules/README.md` 的文件对照表。手册 8.5：「规则变化 → 同步 README、07、08 及相关证据规则」。

## 五、当前已知的欠账

见 `04-processing/reports/compliance-ledger.md` 末节。不要假装它们不存在：
`check_pipeline.py --semantic` 现在就是红的，这是设计，不是故障。

1.3.1／1.3.2 拿第一章实跑后已修：子类两套表、16 条来源错配、分类账缺失、
`skeleton` 与 `cards_from_source` 的路径错、unittest 从 0 补到 56。
实录见 `04-processing/reports/2026-12-07-史前时代/chapter-run-verification.md`。

1.3.3 拿第二章跑完，修的是"怎么知道自己错了"：新增 `audit_reading.py` 做机器提案 vs
人工清单的对账（本章精确率 30%／召回 26%）、建卡队列不再把已建的卡列进待建、
隔离区改按章标注。实录见 `04-processing/reports/2026-12-07-早期文明/boundary-reading.md`。
**最该记住的一条**：抽取器按名字后缀抓，本章 5 个文明一个都没抓到（`civilization` 采纳 0）——
不是判错，是它的要件检测器要的东西，叙述式文本不给。
**没修的仍是那三件**：357 行判读、42 张准入、26 条关系门禁——都要人读，脚本替不了。
