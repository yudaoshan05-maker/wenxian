# -*- coding: utf-8 -*-
"""一次性修正：第 8 章 8 处跨卡重复引文改为行内互不重叠片段。"""
from pathlib import Path

root = Path(__file__).resolve().parent
FIX = {
    "_ch08_w2.py": [
        ('("contribution_scope", "L57", "他融合了自己对罗马考古、法国饰品和意大利文艺复兴装饰的综合，创建了新古典主义风格")',
         '("contribution_scope", "L57", "他融合了自己对罗马考古、法国饰品和意大利文艺复兴装饰的综合")'),
        ('("birth_death", "L69", "托马斯·齐本德尔（1718—1779年）")',
         '("birth_death", "L69", "托马斯·齐本德尔（1718—1779年）原先的风格")'),
    ],
    "_ch08_w3.py": [
        ('("publishing_roles", "L101", "这些订单在伊特鲁里亚工厂中进行装配并寄送给顾客")',
         '("publishing_roles", "L101", "威治伍德在市场营销方面同样野心勃勃")'),
        ('("visual_features", "L95", "弗拉克斯曼还制作了6位希腊缪斯的模型，并将其应用于多种用途")',
         '("visual_features", "L95", "白色的浮雕装饰会在模具中分别制作，然后再与器皿的主体黏合在一起")'),
    ],
    "_ch08_w4.py": [
        ('("author", "L364", "本人是一名观鸟爱好者和自然主义者")',
         '("author", "L364", "本人是一名观鸟爱好者和自然主义者，而且在为众多18世纪作者绘制精巧的书籍插图之外")'),
    ],
    "_ch08_w5.py": [
        ('("contribution_scope", "L383", "绘制了这则广告")',
         '("contribution_scope", "L383", "插画师乔治·克鲁克山（George Cruikshank, 1792—1878年）")'),
        ('("contribution_scope", "L464", "只有费金斯定义其为无衬线字体并沿用至今，成为使用最广泛的名称")',
         '("contribution_scope", "L464", "只有费金斯定义其为无衬线字体")'),
    ],
    "_ch08_w6.py": [
        ('("contribution_scope", "L474", "在 1765 年取得了突破并发布了第一幅时间线图")',
         '("contribution_scope", "L474", "在 1765 年取得了突破")'),
        ('("year", "L474", "在 1765 年取得了突破并发布了第一幅时间线图")',
         '("year", "L474", "发布了第一幅时间线图")'),
    ],
}
for name, pairs in FIX.items():
    p = root / name
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in s:
            print("未找到", name, old[:50])
            continue
        s = s.replace(old, new, 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    print(name, "done")
