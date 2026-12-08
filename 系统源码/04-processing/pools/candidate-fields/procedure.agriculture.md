# 子类缺口：procedure.agriculture（耕作与畜力技术）

- 受控表位置：`01-rules/01-sub-types.md` → procedure（8 个子类均为材料工艺）
- 需求：耕作与畜力装备的工序——重轮犁、颈圈、马蹄铁、马镫，含步骤/工具/动力参数
- 为什么不转正：procedure 的 8 个受控子类是 metalworking / glassmaking / ceramic /
  woodworking / textile_production / writing_material / printing / construction，无农耕类；
  最近的是 construction 或 metalworking，但重轮犁与马具既非建造亦非单纯金属加工
- 现有对象（**1 个，门槛 ≥5**）：
  1. 中世纪重轮犁与马具革新 / medieval-horse-gear（ch04 L25/L27/L33）
- 状态：候选。攒够 5 个同类才提交转正（手册 8.5）；达标前卡片 `sub_type` 留空。
  注意与 `procedure.lithic.md`（石器打制）是不同缺口，不合并计数。

> 由第 4 章逐小节精读（2026-12-07，1.3.11）建立。不删除、可复活。
