# 第 6 章重读·知识元类型与字段适配（1.3.16 第一步产出）

**范围**：`ch06/original.md` L7—L756；本轮新增 205 卡 / 393 证据行。

## 一、类型的实际分布

| 类型 | 数 | 判定口径 | 代表 |
|---|---|---|---|
| person | 67 | 有姓名、身份与至少一项行为/年序/作品 | 古腾堡、舍弗、丢勒、托里、加拉蒙蒂、卡克斯顿、普拉丁、苏莱曼、沙阿·库鲁 |
| concept | 50 | 无独立指称物、以论断或机制为内容 | 帝国企业授权、赞助约束、字体与书法分离、贸易→生产转型、阿拉伯字模独立雕铸 |
| publication | 27 | 可指名的书/图册/印本 | 《伟大的复兴》《纽伦堡纪事》（旧）《鲜花遍野》（旧）《美洲发现史》《阿拉伯语字母表》 |
| work | 20 | 可制造、可使用的器物/图像 | 亚塔安弯刀、大射石鼓炮、苏雷曼尼亚火盆、百褶裙椅、拉盖书桌雏形 |
| institution | 18 | 可设立、可雇工的组织 | 苏比亚克印坊、克拉纳赫工坊、普拉丁印坊、托普哈内铸造厂、皇家画坊 |
| term | 15 | 可命名的字/体/纹/礼制 | Textura、迪瓦尼、murassa、纳什基、菲尔字体、Vaybertayts |
| building | 4 | 有形制与年代 | 苏比亚克修道院、凡尔赛宫、苏丹艾哈迈德清真寺、苏雷曼尼亚清真寺 |
| place | 2 | 有行政或地理范围 | 果阿、伊兹尼克 |
| procedure | 1 | 有工序链 | 失蜡法铸铜 |
| event | 1 | 有日期与结果 | 1453 年攻陷君士坦丁堡 |

## 二、字段适配的三类判断

1. **概念卡不套用器物字段**。旧版常把「印刷术」「军械厂生产线」写成 procedure 而字段填 process_steps 一句话；本轮把「印刷需求的三种动力」「反对装饰的荷兰取向」这类无工序的论断一律归 concept，用 thesis / constitutive_terms / context / evolution / influence / critique 六格。
2. **人物卡只用受控八格**。67 张人物卡全部只用 birth_death / occupation / education / associated_institutions / contribution_scope / representative_works；不写「评价」「影响」类非受控字段，评语（如「平凡无奇」「多才多艺但低产」）一律进 limits 或 HINTS，不进字段。
3. **器物与出版物分开口径**。可制造可使用的（弯刀、火盆、铠甲、炮）归 work，用 title_original / creator / year / medium / format / visual_features / what_it_encodes；可阅读的印本归 publication，用 title_original / author / publisher / publication_year / edition / contents / bibliographic_boundary。装帧、图版、字体等工艺描述不塞进 publication.contents。

## 三、本轮新遇到的字段缺口（只报不改）

| 情形 | 例 | 处理 |
|---|---|---|
| 一对君主只以并称出现 | 费迪南德与伊莎贝拉 | 合为一卡（catholic-monarchs），不拆两卡伪造各自年序 |
| 匿名作者只有假名 | 「E. S. 大师」「纸牌大师」 | 以假名建 person 卡，limits 写明「真名不传」 |
| 机构与工艺同句 | 威尼斯军械厂（机构）+ 水道流水线（工序） | 分两卡：旧卡 procedure 记工序，本轮 institution 记厂址、年代、雇工 |
| 同一实体跨章已立卡 | 卡斯隆（ch08）、雅谷特（ch04）、斯托克斯塔德（ch01） | 不重复立卡；本章证据改挂观念卡或登记 GAPS |
| 姓氏跨行断于两行 | 「克劳德·加拉蒙蒂（Claude」/「Garamond，约1490—1561年）」 | 只取一行片段取证，不跨行拼接姓名 |

## 四、字段与证据的机械一致性

- `apply_reviews` 的 3A 检查（正文字段在证据表无同名行）：**0 处**。
- 393 条证据全部有字段归属，无「有字段无行」的悬空字段。
- 53 张单证据卡的字段全部落在该唯一句上，未出现「一字段多论断、只有一行覆盖」的隐性问题（见缺口报告 3B 24 条）。
