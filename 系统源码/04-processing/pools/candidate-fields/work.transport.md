# 子类缺口：work.transport（船 / 车）

- 受控表位置：`01-rules/01-sub-types.md` → work
- 需求：**运载器**——水上船舶与陆上车乘，与「容器/家具/武器/印章」并列
- 为什么不转正：work 受控表 12 个子类里没有运载器；现有最近的是 `machine`（陶轮、犁），
  但船与车不是"机器"，它们是成品器物
- 现有对象（**15 张已落盘卡 + 1 个仅登记未落卡的候选对象，已过门槛 ≥5**）：
  1. 无甲板长艇（ch02 L78）
  2. 双排桨快艇 / biremes（ch02 L78）
  3. 三排桨座战船 / trireme（ch02 L80、L88）
  4. 四排桨帆船（ch02 L80）
  5. 五排桨帆船（ch02 L80）
  6. 轮动车辆（ch02 L60）
  7. 二轮战车（ch02 L60）
  8. 维京长船 / viking-longship（ch04 L15；桅杆方帆+桨手，北欧远洋劫掠船）
  9. 中式帆船 / chinese-junk（ch05 L31；方尾平底纵帆船）
  10. 宋代明轮战船 / song-paddle-warships（ch05 L67；明轮驱动，装备火药弹射器）
  11. 卡拉维尔轻帆船 / caravel（ch06 L95；两到三桅、三角帆、阔体，葡萄牙探险用）
  12. 克拉克大帆船 / carrack（ch06 L97；三到四桅、大吨位，印度航线与横渡大西洋）
  13. 快速平底船 / fluyt（ch06 L110；长窄三桅、单层甲板大货仓，荷兰货运专用）
  14. 地中海轻帆船 / ottoman-light-galley（ch06 L655；**仅登记为候选对象，本轮未落卡**，见 `ch06-close-reading.md` 奥斯曼节）
  15. 桦树皮独木舟 / birchbark-canoe（ch07 L180；北美原住民以桦树皮制成、被美国制造商吸纳设计思想的轻型独木舟）
  16. 安宅船与铁甲战船 / atakebune-ironclad（ch07 L450；织田信长命九鬼嘉隆建造、覆铁甲的大型战船）
- 状态：**候选，已达标**。按手册 8.5，攒够门槛即可提交转正；转正需同步改
  `01-sub-types.md`、`type-rules.yml` 的 `sub_types`，并过 `test_subtypes.py` 的 md↔yml 比对。
- 达标前，卡片 `sub_type` 留空（规则 4.3 第 1 条：写不出受控值就留空，不造新值）。

> 由第 2 章边界审查（2026-12-07）建立。这是三只池里**第一条达到门槛**的条目——
> 它可以转正，不是"等更多材料"。是否现在转正，等一句明确指令。

## 附：本章另外两个受控表缺口（未达门槛）

| 缺口 | 位置 | 现有对象 | 门槛 | 说明 |
|---|---|---|---|---|
| `civilization` 三子类无一适配爱琴海 | `01-sub-types.md` → civilization | 2（已独立建池，见 `civilization.aegean.md`） | ≥5 | 爱琴海不是河谷文明，也不是古典/中世纪；本表不重复计数 |
| `concept` 五子类（periodization / style_concept / theory / ideology / doctrine）无一适配「文明」 | `01-sub-types.md` → concept | 文明（1） | ≥5 | 「文明」是分析范畴，不是分期或风格 |
