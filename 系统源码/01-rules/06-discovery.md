# 知识发现：五层

手册第九节。**结构是从 KU 涌现的，不是预设的。**

## 一、五层与门槛

| 层 | 是什么 | 成立门槛 | 本库现状 |
|---|---|---|---|
| **KU** 知识元 | 15 类之一 | 过准入四问 | 42 张（主库 16、隔离 26） |
| **Topic** 主题 | 一组 KU 围绕一个可研究问题 | **≥2 个 KU** 且能说清问题 | **0 个** |
| **Theme** 问题群 | 多个 Topic 反复共现的稳定问题群 | 多个 Topic 共现 | 0 个（`domain.yml` 的 W/A–E 是**分类轴**，不是 Theme） |
| **Dimension** 分析轴 | 多个 Theme 共享 | 多个 Theme 共享 | 0 个 |
| **Domain** 总问题域 | 多个 Dimension 围绕 | 多个 Dimension 围绕 | 0 个 |

## 二、为什么现在是 0 个

手册 8.1／第九节的触发条件是「**新增或修改 KU 攒够 20 个**」。
本库**主库只有 16 张卡**（示范稿 6 + 第 1 章 10），隔离 26 张不计入主库。

所以 `structure/` 为空**不是欠账，是未达触发门槛**。这一点此前记反了：
`03-knowledge/structure/README.md` 曾写"42 张卡早过 20 张攒批线"，
实际是 16 张，**没到线**。1.3.0 改正如上。

要触发第一次发现，需要主库先到 20 张（差 4 张），或者用户确认隔离区某章、
把该章卡片转正。**不许为了凑数建卡**——凑出来的 Topic 是预设，不是涌现。

## 三、Topic 不是主题标签

三处最容易混的东西：

| 名字 | 是什么 | 谁定 |
|---|---|---|
| `domain.yml` 的 W1.1、A.3 | **预设分类轴**，建库时就写好的格子 | 人（建库时） |
| `structure/themes/<code>.md` | 从多个 Topic 共现里**涌现**的问题群 | Agent 发现后 |
| `structure/topics/<slug>.md` | 围绕一个**可研究问题**的一组 KU | Agent 发现后 |

本库 42 张卡上原挂着 `primary_theme: W3.2` 之类的字段，挂的是**分类轴**。
1.3.0 迁移把它移到 `structure/axes/`（明确命名 `axes` 而不是 `themes`），
就是为了不把"格子"冒充成"涌现"。

## 四、多对多，不是树

**一个 KU 属于多个 Topic；层级重叠交叉，不是树状排他**（手册第九节）。

这也是本库必须把层级移出卡片的原因：卡片只能写一个 `primary_theme`，
写不出一个 KU 同时属于三个 Topic。迁移后的写法：

```yaml
# structure/topics/script-and-empire.md
slug: script-and-empire
question: 文字的发明与权力的集中是否互为条件？
members:
  - units/terms/cuneiform
  - units/polities/sumer
  - units/works/sumerian-cylinder-seal
status: active
```

一份 KU 出现在多份 Topic 的 `members` 里，是正常的，不是重复。

## 五、生命周期

`active` → `dormant` → `revived`。**不删除**（`06-dormancy.md`）。

## 六、增量发现

手册：攒够 20 个新 KU 触发**增量**发现，只重推理受影响的节点，不整库重跑。
本库现在没有任何结构节点，所以第一次是"初始化发现"，之后才是增量。
`structure_build.py` 只负责把节点汇总成索引，**不负责发现**——发现是 Agent 的语义任务。
