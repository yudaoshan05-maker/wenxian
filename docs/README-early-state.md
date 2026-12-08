# my-agent · 知识蒸馏系统（信息图表史 / 世界设计史）

> **存档说明**：本文件是 2026-12-07 项目早期（42 张卡片）的状态说明，作为建设过程留痕保存在 `docs/`。**当前快照**（4018 张卡片、10269 条证据行、262 条关系边）以仓库根 `README.md` 与 `report/知识库建设报告.md` 为准，本文件中的数字请勿用作当前统计。

按《知识蒸馏系统搭建手册》搭建的个人知识库。目录即契约，规则即代码，边界写在文件里。

## 现在是什么状态（2026-12-07 · rules 1.3.3）

| 项 | 值 |
|---|---|
| 卡片 | **42**（本书 36 = 主库 10 + 隔离 26；另有信息图表史旧卡 6） |
| 类型 | 15 类中用到 10 类（`family/archive/concept` 零实例）；第 2 章实测 `civilization` 候选 10 条、采纳 0 |
| 证据行 | **369** 条（9 列，逐字引文从源文摘取） |
| 判读覆盖 | 18 / 369（5%）：两卡示范 12 + 试点卡 6 |
| 派生状态 | unverified 41 · **source_backed 1**（levallois-technique，首张打通） |
| 关系 | 26 条边：supported 1 · pending 25 |
| 结构 | Topic 0（本书主库 10 张，未到 20 的门槛）· axes 17（分类轴，不是 Theme） |
| 分类账 | 3 批：第 1 章 18 条、**第 2 章 169 条（全部裁定）**、第 3 章 81 条 |
| 测试 | 6 个文件 / 56 用例，全绿 |
| validate | E 0 / W 5（W006 书目级卡提示） |
| check_pipeline | 机械通过 |
| check_pipeline --semantic | 未通过（准入 41 张未裁定——试点已放行 1 张） |
| 机器提案质量 | 第 2 章实测：采纳精确率 30%（22/74）· 召回 26%（22/86）· 漏抽里 34/55 是后缀表不覆盖 |

**一句话**：机械层齐了，语义层没走。这不是"做完了"，是"该走的路铺好了"。
详见 `04-processing/reports/compliance-ledger.md`。

## 目录（手册 3.1）

```
01-rules/        26 份规则 + domain.yml + type-rules.yml + predicates.yml + templates/
02-sources/      registry.yml + <来源>/chNN/original.md
03-knowledge/    units/(15 类目录) · evidence/(9 列表) · structure/ · external/ · relations.json · graph.json · graph.html
04-processing/   catalog/(分类账) · pools/(三只池) · reports/(报告)
05-scripts/      validate · status · index · graph · structure_build · check_pipeline · semantic_review · verify_fullmd · adapt · adapt_types
06-ui-preview/   静态原型（空）
```

## 常用命令

```bash
python 05-scripts/validate.py                    # 格式与受控表
python 05-scripts/status.py                      # 状态派生（只报告）
python 05-scripts/status.py --fix                # 回写派生状态
python 05-scripts/check_pipeline.py              # 机械检查
python 05-scripts/check_pipeline.py --semantic   # 语义也要求
python 05-scripts/semantic_review.py             # 判读覆盖率
python 05-scripts/verify_fullmd.py               # 转写覆盖与收尾
python -m unittest discover -s 05-scripts -q     # 7 个测试文件 / 61 用例
python 05-scripts/audit_reading.py --workdir <批次>   # 机器提案 vs 人工清单
python 05-scripts/adapt_types.py --check             # 类型与字段适配（只报告）
python 05-scripts/adapt_types.py --apply             # 同上的可复算归一（幂等）
```

改完任何卡片后按手册 8.4 顺序跑：`status → index → graph → structure_build → unittest → check_pipeline`。

## 三条不可越的边界

1. **脚本不判语义**。`adapt.py` 只出**提案**（列名 `proposal`），判型、准入、角色、支持关系都是 Agent 的活。
   `status.py` 只做派生，`graph.py` 只做归一，`index.py` 只做汇总。
2. **状态不手填**。`evidence_status` / `confidence` 由 `status.py` 算；手填等于伪造。
3. **不为单案例开新类型/谓词/字段**。先进池，攒够同类再涌现（`01-rules/06-emergence.md`）。

## 待办（按优先级）

1. **语义判读 357 行**（`evidence/_review.yml`）——不判，全部卡停在 unverified。
2. **准入裁定 42 张**（`catalog/card-admission.yml` 的 `role: needs_review`）。
3. **117 行 `quote_unmatched`**：引文所在行不含被引对象名，须回原文改定位。
4. **关系门禁** 26 条边（`_relation_reviews.jsonl`）。
5. 本书主库从 10 张涨到 20 张，才够触发第一次知识发现。
6. **第 2 章未跑**：19 张卡在隔离区、无 admit 记录，等原文逐章确认后再跑（第 3 章 52 条同样未裁）。
7. 6 张信息图表史旧卡与本书混放：要决定保留、另立 work，还是标 superseded。

## 历史

- 目录按手册 3.1 重建、规则与脚本配套：`04-processing/reports/directory-migration.md`
- 与手册的差距台账：`04-processing/reports/compliance-ledger.md`
- 15 类扩类实录：`04-processing/reports/type-expansion.md`
- 第一章端到端复核（1.3.1 修正）：`04-processing/reports/2026-12-07-史前时代/chapter-run-verification.md`
- 第二章边界审查与发现（1.3.3）：`04-processing/reports/2026-12-07-早期文明/boundary-reading.md`
- 类型演化（含对 COPYS 的改动）：`01-rules/01-evolution.md`
