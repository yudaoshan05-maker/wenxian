# 建卡队列 · 2026-12-07-古典时期

来源：`02-sources/margolin-world-design-history/ch03/original.md`　·　裁定建卡 7 条　·　台账 `triage.yml`

## 待建

| id | 候选 | 类型 | sub_type | 行 | 图版 | 密度 | 理由 |
|---|---|---|---|---|---|---|---|
| C019 | 哈尔斯塔特文化 | culture | archaeological_culture | L122/124 | — | 0 | 人工复核：建卡 |
| C039 | 拉坦诺（La Tène）文化 | culture | archaeological_culture | L124 | — | 1 | 人工复核：建卡 |
| C062 | 菲隆 | person | inventor | L48/138 | — | 0 | 人工复核：建卡 |
| C059 | 罗马帝国 | polity | empire | L14/16/74/118/124/126/134 | — | 1 | 人工复核：建卡 |
| C003 | 《力学纲要》 | publication | monograph | L138 | — | 0 | 人工复核：建卡 |
| C014 | 克里斯莫斯椅 | work | furniture | L36/38/43/46 | 图3.02 | 0 | 人工复核：建卡 |
| C048 | 波特兰花瓶 | work | vessel | L84/88/92 | 图3.05 | 0 | 人工复核：建卡 |

批量出骨架：

```bash
python 05-scripts/adapt.py skeleton --workdir 2026-12-07-古典时期
```

## 待排（11 条）

材料够，这批不做。列出来是为了不遗忘——不是归档。

| id | 候选 | 类型 | 行 | 为什么不排期 |
|---|---|---|---|---|
| C017 | 古罗马方块大写字母 | term | L118 | 人工复核：材料够，本轮不排期 |
| C023 | 安色尔字体 | term | L66 | 人工复核：材料够，本轮不排期 |
| C030 | 希腊雅典赤陶基里克斯 | work | L31 | 人工复核：材料够，本轮不排期 |
| C032 | 庞贝（Pompeii）古城 | place | L98 | 人工复核：材料够，本轮不排期 |
| C038 | 拉丁字母 | term | L66 | 人工复核：材料够，本轮不排期 |
| C044 | 方形大写字体 | term | L118 | 人工复核：材料够，本轮不排期 |
| C046 | 汽转球 | work | L48 | 人工复核：材料够，本轮不排期 |
| C051 | 玻璃吹制 | procedure | L84 | 人工复核：材料够，本轮不排期 |
| C054 | 简写大写字体 | term | L113/118 | 人工复核：材料够，本轮不排期 |
| C064 | 赫库兰尼姆古城 | place | L98/118 | 人工复核：材料够，本轮不排期 |
| C065 | 赫格索（Hegeso）石碑 | work | L43 | 人工复核：材料够，本轮不排期 |

出这批的骨架：`python 05-scripts/adapt.py skeleton --workdir 2026-12-07-古典时期 --status defer`
