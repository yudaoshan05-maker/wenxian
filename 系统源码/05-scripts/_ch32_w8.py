# -*- coding: utf-8 -*-
"""ch32 第 8 批：埃及阿拉伯字母、书法与语言研究院（L185）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

EG = "近东中东·埃及书法与印刷"

ITEMS = [
    card("C9662", "arabic-letter-center-egypt", "concept", "阿拉伯字母中心转移到埃及", "Arabic script centre shifts to Egypt", "L185",
         "奥斯曼瓦解与土耳其改用拉丁字母后，埃及成为阿拉伯语印刷出版中心。",
         "Egypt became the centre of Arabic print after Turkey's script reform.",
         [("thesis", "L185", "随着土耳其采用拉丁字母，阿拉伯字母的中心来到了埃及"),
          ("context", "L185", "这里自19世纪以来就是阿拉伯语印刷和出版业的中心，它从发音、书写以及印刷形式方面将阿拉伯语发展为现代语言")],
         section=EG),

    card("C9663", "arabic-language-academy", "institution", "阿拉伯语言研究院", "Arabic Language Academy", "L185",
         "1932 年由皇室赞助成立、教育部管理，旨在改造古典阿拉伯语并减少文盲。",
         "The academy modernized Arabic and promoted literacy.",
         [("official_name", "L185", "阿拉伯语言研究院"),
          ("active_period", "L185", "1932年"),
          ("institution_type", "L185", "由皇室赞助成立，教育部负责管理"),
          ("collections", "L185", "研究院成立的目的之一是改造古典阿拉伯语，使之适应现代用法，其次是减少阿拉伯语地区的文盲。基于后一个目标，研究院在1938年发起了一场运动，其目的在于使得阿拉伯语更易读写")],
         section=EG),

    card("C9664", "arabic-alphabet-reform-debate", "concept", "阿拉伯字母改革争论", "Debate over Arabic alphabet reform", "L185",
         "拉丁化、元音符号和字体数量削减等方案并置，最终字母表变化有限。",
         "Competing script reforms produced little actual change.",
         [("thesis", "L185", "最为激进的建议来自阿卜杜勒·阿齐兹·法赫米（Abdul Aziz Fahmi，生卒不详），他建议采取10年前土耳其的做法，用拉丁字母替代阿拉伯字母"),
          ("context", "L185", "威尔海姆·斯比塔（Wilhelm Spitta），埃及国家图书馆的德国主管，曾在1880年时提出过类似的观点，虽然他来自欧洲，但这一观点很容易被视为具有强烈殖民性质"),
          ("constitutive_terms", "L185", "伊莱亚斯·阿卡维（Elias Akkawi，生卒不详）和其他人则强调将元音符号加入字母，最大程度上减少字体的数量"),
          ("result", "L185", "然后，尽管提议很多，字母表却没有多少变化")],
         section=EG),

    card("C9665", "abdul-aziz-fahmi", "person", "阿卜杜勒·阿齐兹·法赫米", "Abdul Aziz Fahmi", "L185",
         "生卒不详，主张像土耳其一样以拉丁字母替代阿拉伯字母。",
         "Fahmi proposed replacing Arabic script with Latin letters.",
         [("birth_death", "L185", "阿卜杜勒·阿齐兹·法赫米（Abdul Aziz Fahmi，生卒不详）"),
          ("contribution_scope", "L185", "他建议采取10年前土耳其的做法，用拉丁字母替代阿拉伯字母")],
         section=EG),

    card("C9666", "wilhelm-spitta", "person", "威尔海姆·斯比塔", "Wilhelm Spitta", "L185",
         "埃及国家图书馆德国主管，1880 年提出类似拉丁化观点，带殖民性质。",
         "Spitta advanced a similar, colonial-inflected script proposal.",
         [("occupation", "L185", "威尔海姆·斯比塔（Wilhelm Spitta），埃及国家图书馆的德国主管"),
          ("contribution_scope", "L185", "曾在1880年时提出过类似的观点，虽然他来自欧洲，但这一观点很容易被视为具有强烈殖民性质")],
         section=EG),

    card("C9667", "elias-akkawi", "person", "伊莱亚斯·阿卡维", "Elias Akkawi", "L185",
         "生卒不详，主张加入元音符号并减少字体数量，1943—1944 年出版字母表方案。",
         "Akkawi proposed vowel marks and published alphabet schemes.",
         [("birth_death", "L185", "伊莱亚斯·阿卡维（Elias Akkawi，生卒不详）"),
          ("contribution_scope", "L185", "和其他人则强调将元音符号加入字母，最大程度上减少字体的数量"),
          ("representative_works", "L185", "1943年至1944年间，阿卡维（Akkawi）曾出版发行过几版推荐使用的字母表（图32.11）")],
         section=EG),
]
