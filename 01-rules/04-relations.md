# 关系与谓词

手册第七节。谓词表是 `predicates.yml`（唯一机器事实源，44 条正向 + 反向），
演化与退役清单见 `04-relation-evolution.md`。

## 一、关系写在正文，不写在元数据

手册 5.1「一条信息只在一个层」：亲缘、师承、创作者、委托人、成员、收藏，一律进关系层。
14 项元数据里没有 `relations` —— 1.3.0 已把 42 张卡的 `relations:` 全部迁进正文。

## 二、行格式

```markdown
## 关系

- 创作者（creator_of）：[《力学纲要》](../../units/publications/mechanics-syntaxis.md)。他编撰了这部力学著作。
```

四件事必须齐：

| 元素 | 例子 | 机器怎么用 |
|---|---|---|
| 中文标签 | `创作者` | 人读 |
| 谓词 id | `（creator_of）` | `graph.py` 解析、`validate.py` 查受控 |
| 链接 | `[…](../../units/<类型>/<slug>.md)` | 目标卡；路径必须真实存在 |
| 说明 | 一句中文 | 保留判断依据 |

**为什么要写谓词 id**：中文标签会重名（"创作者"可以是 `creator_of` 也可以是 `author_of`），
而中文标签又是给人看的。两者都写，机器和人都不会误读。手册示例只写中文，
本库多写一个 id —— 这是为可校验付的代价，不是风格偏好。

## 三、双向都写，机器存一条

手册 7.2：**每条一行、谓词受控、链接指向对方卡、双向都写、机器去重存一条边。**

- 两个端点各自写自己那一侧（`A --creator_of--> B` 与 `B --created_by--> A`）；
- `graph.py` 按 `inverse` 归一到同一张边，`mirrors` 记镜像数；
- 只写一侧 = `缺镜像`，`graph.py` 会报。

## 四、domain/range 是强制表

`member_of` 只允许 `person → family/institution/polity`。不符的**不建**（E031）。

这条不是形式：1.3.0 收表时它抓出 3 条真错（见 `04-processing/reports/type-expansion.md` §四），
其中 `polity --located_at--> place` 是"苏美尔位于美索不达米亚"——polity 是"位于"，
不是"在……处所"，应为 `located_in`。

## 五、禁止泛关联

`related_to`、`associated_with` 一律禁止（E030）。
两个对象确实有关但说不出谓词 → 写进 `### 待定（证据不足，未进边表）`，
同时进 `pools/candidate-relations/`。**不进边表，也不硬套最接近的谓词。**

## 六、关系门禁

正式边必须经 `03-knowledge/evidence/_relation_reviews.jsonl` 显式放行：

- `verdict: supported` + `reviewed: true` + 方法/依据/理由；
- 断言指纹匹配（改内容或来源即失效）；
- 证据不足保持 `pending`，**不因带引注自动转正**。

当前状态：26 条边全 `pending`，`_relation_reviews.jsonl` 为空。
这不是漏做——引注只能说明"有这么一句"，不能说明"这条关系成立"。
`graph.py` 如实把它们标成 pending，`graph.html` 里可以看到。
