# 目录迁移记录（→ 手册 3.1）

日期：2026-12-07 · 执行人：Agent · 用户指令：「将 my-agent 目录修改成知识蒸馏手册中的 3.1 目录」

## 迁移前 → 迁移后

| 迁移前 | 迁移后 | 说明 |
|---|---|---|
| `00-rules/01-pipeline.md` | `01-rules/07-pipeline.md` | 文件名按手册 |
| `00-rules/02-taxonomy.md` | `01-rules/01-taxonomy.md` | |
| `00-rules/03-hierarchy.md` | `01-rules/06-structure.md` | 手册归入 `06-*.md` |
| `00-rules/04-field-contract.md` | `01-rules/02-fields.md` | |
| `00-rules/05-relations.md` | `01-rules/04-relations.md` | |
| `00-rules/06-evidence.md` | `01-rules/05-evidence.md` | |
| `00-rules/07-writing.md` | `01-rules/03-content.md` | |
| `00-rules/08-boundary.md` | `01-rules/08-quality.md` | 机器边界 → 质量门禁位 |
| `00-rules/relation-types.yml` | `01-rules/predicates.yml` | 手册的"唯一机器事实源"名 |
| `10-domain/domain.yml` | `01-rules/domain.yml` | 手册无此文件，属本库自加 |
| `10-domain/type-rules.yml` | `01-rules/type-rules.yml` | 同上 |
| `10-domain/migration-map.md` | `01-rules/01-evolution.md` | |
| `20-sources/` | `02-sources/` | 新增 `registry.yml` |
| `30-knowledge/units/` | `03-knowledge/units/` | 新增派生 `_index.json` |
| `30-knowledge/claims/` | `03-knowledge/evidence/` | 手册的证据层 |
| `30-knowledge/structure/` | `03-knowledge/structure/` | 补 `dimensions/` `domains/` |
| `30-knowledge/_work/<批次>/triage.yml` | `04-processing/catalog/<批次>/triage.yml` | **分类账**与报告分离 |
| `30-knowledge/_work/<批次>/*.md` | `04-processing/reports/<批次>/*.md` | 候选、审查、队列、复核定稿 |
| `30-knowledge/_work/ledger.yml` | `04-processing/catalog/ledger.yml` | 跨批次账 |
| `30-knowledge/_work/backtest.json` | `04-processing/reports/backtest.json` | |
| `tools/` | `05-scripts/` | |
| `tools/build_index.py` | `05-scripts/index.py` | 输出改为手册指定位置 |
| `40-templates/` | `01-rules/templates/` | 手册无此目录，属本库自加 |
| `50-index/`（units.json / relations.yml / stats.json / INDEX.md） | **撤销**，改为<br>`03-knowledge/units/_index.json`<br>`03-knowledge/relations.json`<br>`03-knowledge/graph.json`<br>`03-knowledge/graph.html`<br>`04-processing/reports/_index.md` | 派生物回到 03-knowledge，人读总览降为报告 |

## 代码改动

| 文件 | 改了什么 |
|---|---|
| `05-scripts/adapt.py` | 常量改 `01-rules`/`03-knowledge`；新增 `wpath()`：`triage.yml` 落 `catalog/`，其余落 `reports/`；批次目录改为「两边各建一次」 |
| `05-scripts/validate.py` | `UNITS`/`TOPICS`/`SOURCES`/`domain.yml`/`predicates.yml` 路径 |
| `05-scripts/index.py` | 重写：输出改为 `03-knowledge/` 下四个派生文件 + 一份报告；主库/隔离分区统计 |
| 全库 75 个 md/yml/py 文件 | 路径引用与规则文件名引用批量迁移 |

## 迁移后验证

```
python 05-scripts/validate.py        → E 0 · W 26（26 条全是 W009 隔离提示）
python 05-scripts/index.py           → 主库 16 · 隔离 26 · 关系 52 · 未镜像 0 · 悬空 0
python 05-scripts/adapt.py backtest  → 42/42
python 05-scripts/adapt.py triage --workdir 2026-12-07-古典时期 --check  → 81 条，裁定 29
python 05-scripts/adapt.py audit --workdir 2026-12-07-古典时期           → A0 B3 C6 D12 E11 F2
```

## 两处未随迁移消失的问题

1. **史前时代、早期文明两批没有 `triage.yml`**：它们建卡早于台账机制，`04-processing/catalog/` 下这两个目录是空的。
   批次账 `ledger.yml` 里也只有古典时期一条。要在账上补齐，得回填两批的候选与裁定。
2. **`04-processing/reports/README-batches.md`** 是原 `_work/README.md` 改名，里面仍是"一个工作目录装全部文件"的旧说明，
   与现在的 catalog/reports 分离不符，需改写。
