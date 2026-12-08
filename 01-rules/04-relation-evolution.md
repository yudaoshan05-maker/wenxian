# 谓词演化与候选关系池

手册 7.1：**44 个正向谓词，未列入的谓词不得使用。**
本文件记录 1.3.0 从 80 条收到 44 条的过程、退役清单、以及新增谓词的正规路径。

## 一、为什么收

| 口径 | 数量 | 说明 |
|---|---:|---|
| 1.2.1 旧表 | 80 | 沿用 COPYS 66 条分组版，另加 `conquered_by`/`conqueror_of` 等 |
| 实际使用 | 24 个名（= 13 对正反） | 52 条关系里出现的全部谓词 |
| 1.3.0 新表 | **44 正向 + 42 反向 = 86 个合法名** | 覆盖已用的 13 对，另补 31 条本领域需要但尚未用到的 |

旧表 80 条里，**43 条从未被任何关系使用**，也未被本领域材料需要。
一张 42 卡的库挂 80 条词表，等于"词表齐备但无人用"——它不是能力，是未消化的库存。

## 二、退役的 43 条（不删文件，只标退役）

物理留在 `04-processing/reports/predicates-80-legacy.yml`，供回溯。分类如下：

| 类别 | 例 | 为什么退役 |
|---|---|---|
| 同义重复 | `text_authored_by`/`text_author_of`（与 `authored_by`/`author_of` 同义） | 一词多写法，图去重时会分裂成两张边 |
| 过度细分 | `illustrated_by`/`illustrator_of`、`compiled_by`/`compiler_of` | 手册的 `illustrates` 一条覆盖；细分无判据 |
| 方向冗余 | `contains`/`includes_unit`、`host_of`/`scene_of`/`occurred_at` | 全部是 `located_in`/`located_at`/`occurred_in` 的反向或变体 |
| 泛关联 | `related_to`、`associated_with` | 手册明令禁止 |
| 领域外 | `laws_of`、`legislates_for` 等 | 本领域材料无对应判据 |

**保留但不推荐的写法**：`contributor_to` 是 `contributed_to` 的第三种写法，
已从词表退役，存量 1 条关系已改写成 `contributed_to`（见 `type-expansion.md` §四）。

## 三、44 条的分组

| 组 | 条数 | 覆盖什么 |
|---|---:|---|
| 创作与制作 | 8 | 谁做的、谁委托的、谁刊行的 |
| 组织与成员 | 6 | 成员、创立、领导、雇佣、赞助、师承 |
| 政治与统治 | 5 | 统治、臣属、征服、前身、都城 |
| 空间与地点 | 5 | 位于、所在、源自、出土、部分 |
| 时间与序列 | 3 | 同时、发生于、阶段 |
| 影响与传承 | 6 | 派生、影响、模仿、复兴、传播、得名 |
| 表现与象征 | 4 | 描绘、象征、铭刻、图示 |
| 记载与著录 | 1 | 见于（仅提及，不能当证据） |
| 分类与同指 | 3 | 实例化、异体、同一 |
| 工艺与技术 | 1 | 采用工艺 |
| 引入与贡献 | 2 | 引入、贡献 |

## 四、写谓词的三条硬规矩

1. **domain/range 不符就不建**。`member_of` 只允许 `person → family/institution/polity`。
   `validate.py` 报 E031。这条会挡掉真实存在的错误：本库有 1 条
   `polity --located_at--> place`，按表应为 `located_in`——polity 是"位于"，不是"在……处所"。
2. **反向谓词也是合法名，但方向要对**。写 `creator_of` 时主语是作品？不是——`creator_of`
   的主语是创作者。`graph.py` 会按 `inverse` 把两侧归一到同一张边，写反了会被去重成**两条边**。
3. **禁止泛关联**。`related_to`、`associated_with` 一出现即 E030。
   若两个对象确实有关但说不出谓词 → 写进正文 `## 关系` 的 pending 子节，不进边表。

## 五、新增谓词的路径

```
① 遇到词表里没有的关系 → 不硬套最接近的
② 写进正文「## 关系」的 pending 子节，注明「缺谓词：<拟名>」
③ 同时登记 04-processing/pools/candidate-relations/
④ 攒够 ≥5 条，或跨 ≥3 个来源 → 评估转正
⑤ 转正时：加进 predicates.yml + 在 §二补一条退役/新增记录 + 跑 validate
```

**不得为单个案例新增谓词**（手册 8.5 同一逻辑：类型如此，谓词同样如此）。

## 五之二、当前池状态

`04-processing/pools/candidate-relations/` 为空。这**不代表没有候选**：
第 3 章台账里有 11 条 `defer`，其中至少 2 条卡在"缺谓词"上
（"城邦与神庙的建造关系" 与 "工艺传统与政体的采用关系"）。
它们现在只写在 `triage.yml` 的 `reason` 里，没有进池，因此不会被计数、不会触发攒批。
把 `reason` 里的谓词缺口抽进池，是本轮之后的第一件待办。

## 六、检查

```bash
python 05-scripts/validate.py     # E030 谓词非法 / E031 domain-range 不符
python 05-scripts/graph.py        # 生成 relations.json，未镜像与悬空计数
```
