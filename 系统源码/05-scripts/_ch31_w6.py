# -*- coding: utf-8 -*-
"""ch31 第 6 批：加拿大农具设备（L109—L117）。"""
import _chapter_util as U
U.CHAPTER = "ch31"
U.CHAPTER_ZH = "英联邦国家：加拿大、澳大利亚和新西兰"
U.VERSION = "1.4.0"
from _chapter_util import card

CAI = "英联邦·加拿大工业"

ITEMS = [
    card("C9231", "canada-farm-equipment-market", "concept", "加拿大农具市场", "Canada's farm equipment market", "L109",
         "二战前三家公司主导农具市场：马西-哈里斯、国际收割机与特克舒特犁公司。",
         "Three firms dominated Canada's farm equipment market.",
         [("thesis", "L109", "在二战之前，主导农具市场的是三家公司：马西-哈里斯（Massey-Harris）、国际收割机（International Harvester）和特克舒特犁公司（Cockshutt Plow Company）"),
          ("context", "L109", "1903年，随着美国领先农具公司国际收割机的加拿大子公司的成立，它成为马西-哈里斯最强劲的竞争对手"),
          ("context", "L109", "1911年，国际收割机收购了克兰桑货车厂（Clatham Wagon Plant），并开始在该厂制造货车，作为其农具系列产品的补充"),
          ("context", "L109", "不过十年后，该厂转向卡车制造，卡车成为其主要产品之一")],
         section=CAI),

    card("C9232", "cockshutt-plow-company", "institution", "特克舒特犁公司", "Cockshutt Plow Company", "L111",
         "规模小，最初犁多售马西-哈里斯；后扩产品线、收购两家车辆公司，向西部农民销售并拓展国外业务。",
         "Cockshutt grew from plows to a wider product line.",
         [("active_period", "L111", "特克舒特犁公司的规模很小"),
          ("context", "L111", "最初其大部分的犁是出售给马西-哈里斯的，直到马西-哈里斯公司收购了维里蒂犁公司（Verity Plow Company），特克舒特犁公司才开始生产属于自己的犁"),
          ("publishing_roles", "L111", "特克舒特扩大了它的产品线，并与一家生产收割设备的美国公司达成协议：在加拿大销售该公司产品"),
          ("publishing_roles", "L111", "随后，特克舒特收购了两家加拿大车辆公司，这使得它能向加拿大西部农民销售其各系列的产品"),
          ("result", "L111", "也正是在加拿大西部，公司业务大大增长，其扩大到国外的业务也成为了其销量的有力补充"),
          ("context", "L111", "虽然特克舒特是耕作设备的生产和改进中的中坚力量，由其生产的组合耕耘机（Tiller Combine），仅用一个简单操作就可以解决破土和播种的工作，但是，该公司还是未能生产出一系列追随农业机械化发展趋势的产品，特别是在燃气动力设备方面")],
         section=CAI),

    card("C9233", "fordson-tractor-impact", "event", "福斯顿拖拉机的冲击", "Impact of the Fordson tractor", "L113",
         "亨利·福特 1917 年推出福斯顿拖拉机，可装配线批量生产，成农业向汽油动力转型核心，加拿大公司措手不及。",
         "Fordson transformed farming and caught Canadian firms off guard.",
         [("cause", "L113", "加拿大的农具公司对亨利·福特（Henry Ford）在1917年推出的福斯顿（Fordson）拖拉机所创造的革命毫无防备"),
          ("constitutive_terms", "L113", "福斯顿拖拉机可以像福特T型车一样在装配线上批量生产，这使之拥有了与福特汽车相同的经济规模"),
          ("result", "L113", "福斯顿是农业从动物及蒸汽动力向汽油发动机——这种更为有效的动力设备发展的重大转型的核心所在"),
          ("context", "L113", "美国公司引领着拖拉机的制造，促使加拿大公司不得不安排从美国进口拖拉机或引进美国设计制造的机器"),
          ("context", "L113", "马西-哈里斯也曾尝试制造四轮驱动的多功能拖拉机，但销量不佳导致车辆停产")],
         section=CAI),

    card("C9234", "massey-harris-1930s-success", "concept", "马西-哈里斯 1930 年代产品", "Massey-Harris's 1930s products", "L115",
         "30 年代靠升级脱粒拖拉机与自走式驱动拖拉机成功；自 1910 年 1 号机引领收割脱粒结合产品开发。",
         "Massey-Harris found success with new harvesters.",
         [("thesis", "L115", "20世纪30年代，马西-哈里斯公司还是取得了成功，不过，主要依靠的是另两个产品——一个是带升级版收割脱粒机的拖拉机，该机型的重量比之前型号减少了约3000磅，另一个拖拉机则结合了自走式驱动"),
          ("context", "L115", "从1910年的第1号（Number 1）收割机起，该公司一直引领加拿大制造商开发收割和脱粒功能相结合的产品"),
          ("context", "L115", "虽然第5号（Number 5）收割机仍需一群马来拉动前行，但它已经带有汽油发动机提供动力"),
          ("context", "L115", "之后的版本是由马西-哈里斯工程部（Massey Harris Engineering Department）设计的，并使用了牵引机"),
          ("context", "L115", "1936年，一直以功能为主进行设计的马西-哈里斯很可能受到了美国流线型风格的影响，赋予了产品以一种现代美学")],
         section=CAI),

    card("C9235", "tom-carroll-number-20-combine", "event", "第 20 号自走式联合收割机", "Number 20 self-propelled combine", "L117",
         "1937 年澳裔工程师卡罗尔团队创造第 20 号联合收割机，整合电机与功能只需一名操作者，大幅缩短工时。",
         "Tom Carroll's team created the Number 20 combine.",
         [("date", "L117", "1937年，由一名早年加入公司的澳大利亚机械工程师汤姆·卡罗尔（Tom Carroll, 1888—1968）领导的团队创造了马西-哈里斯自走式联合收割机，被称为第20号（Number 20）"),
          ("context", "L117", "尽管此类型机器并非首创，但马西-哈里斯版的收割机凭借它的创新设计点，最终赢得了联合市场的青睐"),
          ("result", "L117", "由于其电机和所有性能功能都被整合在一台机器中，只需要一名操作者，便可在连续的自动化操作中通过其向上的输送喷嘴收割、打谷并喷射出谷粒流，从而大大减少了整个过程所需要的时间"),
          ("result", "L117", "在最初联合收割机的基础上，通过减少重量和降低成本，该公司又研发出了第21号（Number 21）收割机，并于1940年投入大批量生产，及时解决了因二战带来的农村劳动力紧缺的问题"),
          ("context", "L117", "到此时，加拿大农具公司不再严重依赖美国的设计和专利。它们也一直在开发自己的产品，其中一些已处于世界领先地位，如第21号机动式联合收割机")],
         section=CAI),
]
