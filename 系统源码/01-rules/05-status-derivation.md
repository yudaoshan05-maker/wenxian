# 状态派生

手册 6.4 / P5：**状态不手填**。

```
逐陈述 claim → 证据 → 字段状态 → 整卡取最低
```

## 派生规则

| 条件 | `evidence_status` |
|---|---|
| 缺证据／支持待核／仅模型推断 | `unverified` |
| 有可回访来源，**支持关系已显式核准**，无独立印证 | `source_backed` |
| 同一陈述有 ≥2 个独立分组支持，无未决冲突 | `partially_verified` |
| 完整独立核实 | `externally_verified`（**仅人工**，脚本不自动赋值） |

**confidence**：

| 条件 | 值 |
|---|---|
| 有缺口 | `low` |
| 全有支持但仍有单源 | `medium` |
| 全部独立印证且无冲突 | `high` |

**书目型字段**（研究文献、评价）整体不参与核验与状态派生。

## "整卡取最低"的含义

一张卡有 8 个字段，7 个有 `source_backed`、1 个 `unverified` → 整卡 `unverified`。
**不是平均，不是多数。** 一个字段没证据，整卡就不能声称有来源支撑。

这条会让很多卡的状态变难看。1.3.0 迁移当天 42 张卡全部落 `unverified`，原因只有一个：
**没有任何一条陈述举行级判读**（`_review.yml` 为空）。`source_backed` 要求"支持关系已
显式核准"，没核准就是 `unverified`。

2026-12-07 走通一张试点卡后，本库现状：**unverified 41 · source_backed 1**
（`levallois-technique`）。这条链已被证明能放行，不只是能拦——
过程见 `04-processing/reports/2026-12-07-史前时代/levallois-pilot.md`。

## 派生的三段与谁做

| 段 | 输入 | 谁做 |
|---|---|---|
| 陈述 → 证据 | 证据表 9 列 | Agent 建证据时 |
| 证据 → 支持判定 | `_review.yml` 的 `support_review` | Agent 读原文后判 |
| 判定 → 状态 | 上面两层 | `status.py`，**脚本** |

脚本只做第三段。它不做前两段，因为它不知道该证据支持哪句话（手册 14 节：脚本不判语义）。

## 命令

```bash
python 05-scripts/status.py            # 只报告差异，不写盘
python 05-scripts/status.py --fix      # 回写派生状态
python 05-scripts/status.py --check    # 不一致返回非零
python 05-scripts/status.py --strict   # 支持未核准也返回非零
```

## 本库的一处特例

`chapter_confirmation: unconfirmed` 的 26 张卡已迁到
`04-processing/catalog/_quarantine.yml`。它们在派生时**照常计算**，但在
`check_pipeline.py` 里单列，不计入主库合规率。理由：隔离是"用户未确认章节"，
不是"证据有问题"——两者混在一起，会让主库的合规数字失真。
