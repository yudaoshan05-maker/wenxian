# claim_scope 五级

手册 6.2。回答「**这条证据最多能证明什么**」。

| 级别 | 能证明什么 | 典型证据 |
|---|---|---|
| `entity_identity_only` | 只证明对象存在／身份 | 名录里的一行、图注里的一句 |
| `basic_fact` | 一个基本事实（生卒、地点、尺寸） | "菲隆（约前 280—前 220）" |
| `bibliographic_fact` | 书目信息 | "编撰《力学纲要》（Mechanike Syntaxis）" |
| `source_claim` | 来源里这样说了 | "本章称其为最早的理论家之一" |
| `interpretive_claim` | 解释性主张 | "本章认为这是发明史上的变革性时刻" |

## 单源封顶

**单源一律封顶 `source_backed`，不能越级**（手册 6.2 末句）。意思是：
只有一本书支撑时，`evidence_status` 最高只能是 `source_backed`，
不论 `claim_scope` 写得多高。

反过来也成立：`claim_scope` 高不等于 `evidence_status` 高。
本库 42 张卡全部只有 S1 一个来源组，所以**全部封顶在 `source_backed`**。
这不是缺陷，是诚实——本书的观点没有第二本书核过。

## 怎么定级：从低往高问

1. 这句话在原文里只是**提到**它？→ `entity_identity_only`
2. 原文给了一个可直接抄录的事实？→ `basic_fact`
3. 原文给的是书目信息？→ `bibliographic_fact`
4. 原文对它有**论断**（"最早""最著名""变革性"）？→ `source_claim`
5. 原文在**解释**一个过程或因果？→ `interpretive_claim`

## 降级比升级安全

拿不准时**降一级**。理由：`claim_scope` 写高了，后续会被当成已证事实引用；
写低了，最多是这个证据没被用足，可以随时改高。

本库的默认策略：**卡片正文里的每一句都按它所在段落的性质定级，不用整卡一个级别。**
一张人物卡里，"生卒"是 `basic_fact`，"本章对其历史位置的判断"是 `interpretive_claim`：
同一张卡、同一来源，级别不同。这是正常的，不是不一致。

## 一处本库特有的坑

`source_conflict`（原文前后矛盾）**不能靠提高 `claim_scope` 消化**。
它要做的是：两行证据、两个 `source_span`、`conflicts` 里写清两处各说了什么。
`claim_scope` 仍是各自那一句的级别（通常是 `basic_fact`）。
把矛盾写成 `interpretive_claim` 是掩饰，不是定级。
