# 03 · 层级：domain → dimension → theme → topic → KU

层级不是分类标签，是**检索路径**。一张卡挂错层级，比不挂更糟——它会让查询给出错误的答案。

## 一、五级职责

| 级别 | 数量现状 | 回答什么 | 存哪 |
|---|---|---|---|
| domain | 2 | 这套库研究什么 | `01-rules/domain.yml` |
| dimension | 5 + 5（A–E / W1–W5） | 从哪个角度切 | 同上 |
| theme | 58（35 + 23） | 哪一类稳定问题 | 同上（注册）+ `structure/themes/`（实体） |
| topic | 按需 | 哪个可研究的具体问题 | `structure/topics/` |
| KU | 累积 | 哪个具体对象 | `units/<type>/` |

**版本说明**：v0.1 只有信息图表史一个领域；v0.2 加入世界设计史（W1–W5）。两个领域的 theme 代码不得混挂——
卡片 `primary_theme` 必须属于其 `primary_domain` 的维度，校验器报 E015。

**关键区分**：theme 是"问题群"，跨材料长期存在；topic 是"可研究问题"，能被一篇研究回答。同一批材料可以喂多个 topic。

## 二、KU 的层级字段

```yaml
primary_domain: information-visualization-history-and-theory
primary_dimension: B
secondary_dimensions: []
primary_theme: B.2
secondary_themes: []
role_in_theme: primary_material
topic_memberships:
  - topic: ../../structure/topics/circular-enclosure-and-partition.md
    role: historical_context
    primary: true
    scope_note: 为何挂在这里，一句话
hierarchy_scope_note: 若挂载有争议，写明取舍理由
```

规则：

1. `primary_dimension` 取值只能是 `A`–`E`。
2. `primary_theme` 必须是 `01-rules/domain.yml` 中该维度下的已注册代码。
3. `topic_memberships` 的 `topic` 路径必须真实存在；`role` 取 `enums.role_in_theme`。
4. 一张卡**只有一个** primary_theme；跨主题用 `secondary_themes`，不复制卡片。
5. 挂不上时：`primary_dimension` 照填（必须能判断大类），`primary_theme` 留空，`hierarchy_scope_note` 写清为什么。这算研究债务，不算结构错误。

## 三、role_in_theme：它在主题里干什么

| role | 含义 | 例 |
|---|---|---|
| `primary_material` | 主题的核心一手材料 | 某张图本身就是研究对象 |
| `historical_context` | 提供背景与谱系 | 提供数学基础的人物 |
| `source_publication` | 作为来源出版物 | 统计图形集系列 |
| `definition` | 提供定义 | 某术语的原始定义文本 |
| `procedure` | 提供工艺/方法 | 木口木刻 |
| `case` | 作为案例 | 某次具体制图实践 |
| `comparison` | 作为比较对象 | 与主线对照的另一传统 |
| `actor` | 行动者 | 制图师、统计学家 |
| `institution_carrier` | 制度载体 | 统计局、报社 |
| `reception` | 接受史材料 | 后来的引用与批评 |

同一张卡在不同 topic 里可以有不同 role——这就是 `topic_memberships` 每个条目都带 `role` 的原因。

## 四、什么时候才升级结构

顺序固定：**先 topic，再 theme，后 dimension，最后 domain。** 不能跳。

- 新问题能挂在已有 topic 下 → 不新建。
- 多个 topic 形成稳定问题群，且现有 theme 都装不下 → 新建 theme。
- 至少 5 张卡无法归入现有维度，或 2 个成熟 theme 长期横跨多维度 → 才提 dimension 候选。
- 提候选不是改结构。候选写进 `04-processing/reports/` 的 `open-questions.md`，附：证据、边界测试、对现有层级的影响、未解决项。

**新 theme 的准入**：至少 2 个可操作 topic 的苗头，或 ≥3 张已有卡明确挂不上别处。只为一张卡造 theme，是把噪声制度化。

## 五、代码纪律

1. 主题代码 `A.1`–`E.5`、`W1.1`–`W5.6` 一经使用**永不复用、永不改号**。
2. 废弃主题标 `status: deprecated`，保留代码，在 `01-rules/01-evolution.md` 记去向。
3. 合并主题时，旧代码映射到新代码，卡片改挂但要留迁移记录。
4. 不得出现同一语义两个代码（如 `B.2` 与 `B.2a` 并存）。

## 六、层级自检三问

写完挂载，问自己：

1. 从 domain 往下逐级走，能走到这张卡吗？路径唯一吗？
2. 换一个人按同样规则，会挂到同一个 theme 吗？若不会，说明规则不清或卡片边界不清。
3. 这张卡如果从库里删掉，哪个 topic 会缺材料？答不上来，说明它还没真正归位。
