# 建卡队列 · 2026-12-07-史前时代

来源：`02-sources/margolin-world-design-history/ch01/original.md`　·　裁定建卡 10 条　·　台账 `triage.yml`

## 待建

| id | 候选 | 类型 | sub_type | 行 | 图版 | 密度 | 理由 |
|---|---|---|---|---|---|---|---|
| C001 | 奥杜韦文化 | culture | archaeological | L37/39/49 | 图1.01 | 0 | 人工阅读建卡；有命名遗址（奥杜韦峡谷）与器物组合 |
| C002 | 阿舍利文化 | culture | archaeological | L41/45 | — | 1 | 机器未提案（散文叙述，无「文化」后缀锚点）；人工阅读建卡 |
| C004 | 克里斯蒂安斯泰恩森·托姆森 | person | scholar | L65 | — | 0 | 机器判 reject（13 字长名被当作左端从句）；人工确认是专名，建卡。机器失手的实例 |
| C005 | 奥杜韦峡谷 | place | site | L37 | — | 1 | 机器未提案；人工阅读建卡（奥杜韦文化的命名遗址） |
| C006 | 勒瓦卢瓦技术 | procedure | — | L59 | — | 1 | 人工阅读建卡；procedure 受控表无石器打制子类，sub_type 留空并进 pools/candidate-fields |
| C003 | 三时代体系 | term | classification | L15/65/67 | — | 1 | 机器未提案；人工阅读建卡。是否应判 concept.periodization 待裁定，本轮不改判 |
| C007 | 复合工具 | term | — | L63/75/77 | — | 1 | 人工阅读建卡；term 受控表无器物类别子类，sub_type 留空并进 pools/candidate-fields |
| C008 | 阿舍利手斧 | work | tool | L41/53 | 1.02 | 1 | 人工阅读建卡；证据以图 1.02 图注为主 |
| C009 | 候姆皋弓 | work | weapon | L63 | — | 1 | 人工阅读建卡 |
| C010 | 绳文陶制炊具 | work | vessel | L79/83 | 1.05 | 1 | 人工阅读建卡；证据以图 1.05 图注与陶器讨论为主 |

批量出骨架：

```bash
python 05-scripts/adapt.py skeleton --workdir 2026-12-07-史前时代
```

## 待排（2 条）

材料够，这批不做。列出来是为了不遗忘——不是归档。

| id | 候选 | 类型 | 行 | 为什么不排期 |
|---|---|---|---|---|
| C011 | 《人类进化过程》 | publication | L15 | 仅书名出现一次，无内容可写；可建待排 |
| C018 | 洞穴和岩石绘画 | procedure | L85/93 | 本章有一节描述，但未给可命名作品与年代序列；建卡缺要件，待后续材料 |

出这批的骨架：`python 05-scripts/adapt.py skeleton --workdir 2026-12-07-史前时代 --status defer`
