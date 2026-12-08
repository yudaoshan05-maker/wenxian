# claims/ · 断言与证据

这里放**可以被支持或质疑的判断**，不是知识元。

## 为什么单独一层

知识元回答"这是什么"。研究真正要推进的是"这个判断成立吗"。把二者混在一张卡里，会导致：
- 判断被当成事实沉淀；
- 反例无处安放；
- 无法追踪某句话的证据强度变化。

## 两个文件

### `claim-registry.yml`

```yaml
claims:
  - id: CLM-0001
    statement: 19 世纪统计图集的规模化出版依赖国家统计制度的建立。
    scope: 以英、法两国 1830–1900 年的官方图集为限
    status: tentative          # tentative | supported | contested | retired
    created: 2026-12-07
    ku_refs: []                # 相关 KU 的 slug
    notes: 需补充反例：是否存在无国家统计机构而图集兴盛的地区。
```

### `evidence/CLM-0001.jsonl`

每行一条证据：

```json
{"claim_id":"CLM-0001","doc_id":"2019-rendgen-information-graphics","location":"ch05; L82","quote":"…","direction":"support","strength":"medium"}
```

`direction`: `support` | `challenge`。**反例与支持证据同等重要，必须都记。**

## 规则

1. claim 不是 KU，不进 `units/`。
2. 一条 claim 只有一个 `statement`，不合并多个判断。
3. `status` 由证据决定：有 ≥2 条独立支持且无反例 → `supported`；有实质反例 → `contested`。
4. 引用原文时保留原句，不改写。
5. claim 可以来自 KU 正文中的关键概括，但抽取后 KU 里要保留注明。

## 现状

0 条。种子卡中的"研究归纳"句是 claim 的候选，但尚未抽取——**这是有意的**：先把卡片立住，再抽判断。
