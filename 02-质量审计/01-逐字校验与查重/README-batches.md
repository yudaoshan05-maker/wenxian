# 批次文件说明

手册 3.1 把**分类账**与**报告**分开放，一个批次因此横跨两个目录：

| 文件 | 位置 | 内容 | 谁写 |
|---|---|---|---|
| `triage.yml` | `04-processing/catalog/<批次>/` | 逐条裁定：`machine`（机器判型）/ `suggested`（机器建议）/ `status`（人工裁定）/ `reason` / `merged_into` | 脚本生成，**人只改 status/reason/merged_into** |
| `ledger.yml` | `04-processing/catalog/ledger.yml` | 跨批次账：一章一条，可纵向比较采纳率与建卡数 | 脚本 |
| `candidates.json` | `04-processing/reports/<批次>/` | 抽取与判型的机读全量 | 脚本 |
| `type-adaptation-auto.md` | 同上 | 类型适配报告 | 脚本 |
| `build-queue.md` | 同上 | 裁定建卡的清单（`--check` 生成） | 脚本 |
| `boundary-audit.md` | 同上 | 六组边界审查（`audit` 生成） | 脚本 |
| `review.md` / `open-questions.md` / `workflow-change.md` | 同上 | 人工复核记录、未决问题、流程调整 | 人 / Agent |

## 已有批次

| 批次 | 章节 | triage.yml | 备注 |
|---|---|---|---|
| `2026-12-07-史前时代` | 第 1 章 | 有（18 条） | 2026-12-07 复核时补建：10 建卡 / 5 reject / 2 defer / 1 insufficient |
| `2026-12-07-早期文明` | 第 2 章 | 有（169 条） | 2026-12-07 跑完整流程：111 条候选逐条裁定 + 58 条人工补录；19 张卡补齐 admit 记录 |
| `2026-12-07-古典时期` | 第 3 章 | 有（81 条） | 唯一从一开始就走完整流程的批次 |

第 2 章的候选与裁定只存在于卡片本身，账上没有。这是欠账，不是"没有发生过"。
另：`04-processing/_withdrawn/` 里有一份 2026-12-07 生成的第 2 章批次，属超范围产物，
已撤出活动目录，**不要搬回去当裁定依据**。
