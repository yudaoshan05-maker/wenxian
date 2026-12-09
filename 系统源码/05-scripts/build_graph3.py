# -*- coding: utf-8 -*-
"""三层递进交互式知识图谱（全书 → 章节 → 类型 → 知识元 → 关系邻居）。

产物：
  知识图谱.html              （仓库根目录）
  docs/knowledge-graph.html  （GitHub Pages 在线入口，内容相同）

设计要点：
  1) 第 1 层「全书概览」的 23 个章节节点直接预渲染进 HTML，脚本即使被预览面板
     拦截，打开的瞬间也能看到一张大节点、可读的全书图谱（不是空白骨架）。
  2) 脚本只做增强：点击下钻 / 拖拽平移 / 滚轮缩放 / 点击知识元聚焦关系邻居。
  3) 零外部依赖：数据、CSS、JS 全内联，file:// 双击、预览面板、GitHub Pages 一致。
  4) 所有数字来自 docs/data/graph-data.js，不编造。

复现：cd 系统源码 && python 05-scripts/build_graph3.py
"""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'docs' / 'data' / 'graph-data.js'
SITE = 'https://yudaoshan05-maker.github.io/world-design-history/'

raw = SRC.read_text(encoding='utf-8')
assert raw.startswith('window.GRAPH=')
G = json.loads(raw[len('window.GRAPH='):].rstrip().rstrip(';'))

# 真实章名：从仓库 /01-章节报告 的目录名逐字读取，不手写
CH_NAMES = {}
for d in sorted((ROOT / '01-章节报告').glob('第*章*')):
    part = d.name.split('·', 1)
    if len(part) == 2:
        CH_NAMES[int(part[0].replace('第', '').replace('章', ''))] = part[1]

# 节点按章分组
by_ch = {i: [] for i in range(1, 24)}
node_short = {}
for n in G['nodes']:
    rec = {'id': n['id'], 't': n['t'], 'ty': n['ty'], 'ev': n.get('ev', 0)}
    node_short[n['id']] = rec
    for ch in n.get('ch') or []:
        if ch.startswith('ch') and ch[2:].isdigit():
            k = int(ch[2:])
            if k in by_ch:
                by_ch[k].append(rec)

# 邻接表（关系邻居）
adj = {}
for e in G['edges']:
    s, t, label = e['s'], e['t'], e.get('l') or e.get('p', '')
    adj.setdefault(s, []).append({'id': t, 'p': label})
    adj.setdefault(t, []).append({'id': s, 'p': label})

chapters = []
for i in range(1, 24):
    lst = by_ch[i]
    for n in lst:
        n['nb'] = adj.get(n['id'], [])
    chapters.append({'n': i, 'name': CH_NAMES.get(i, '第%d章' % i),
                     'count': len(lst), 'nodes': lst})

types = {k: {'zh': v['zh'], 'color': v['color']} for k, v in G['types'].items()}
meta = G['meta']
data = {'chapters': chapters, 'types': types, 'meta': meta, 'site': SITE}
data_js = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
data_js = data_js.replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')


def esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def short_name(s, n=9):
    return s if len(s) <= n else s[:n - 1] + '…'


# ---- 预渲染第 1 层：23 章环形大节点（脚本被禁也可读） ----
cx, cy, R = 500, 420, 318
static = []
for idx, ch in enumerate(chapters):
    a = 2 * math.pi * idx / len(chapters) - math.pi / 2
    x, y = cx + R * math.cos(a), cy + R * math.sin(a)
    r = 22 + min(ch['count'], 800) / 800 * 16
    hue = 205 - min(ch['count'], 800) / 800 * 35
    static.append(
        '<g class="chap" data-n="%d" transform="translate(%.1f,%.1f)">'
        '<circle r="%.1f" fill="hsl(%d,62%%,48%%)" stroke="#fff" stroke-width="2.5"/>'
        '<text class="cno" y="6">%02d</text>'
        '<text class="cname" y="%.1f">%s</text>'
        '<text class="cnum" y="%.1f">%d 条</text>'
        '</g>' % (ch['n'], x, y, r, int(hue), ch['n'], r + 20,
                  esc(short_name(ch['name'], 10)), r + 36, ch['count']))
STATIC_L1 = '\n'.join(static)

TPL = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>知识图谱 · 世界设计史（可交互）</title>
<style>
*{box-sizing:border-box}
body{margin:0;font:15px/1.6 -apple-system,"Segoe UI","Microsoft YaHei",sans-serif;color:#1d2b3a;background:#eef3f8}
header{background:linear-gradient(110deg,#16456e,#2e86ab);color:#fff;padding:14px 24px}
header h1{margin:0;font-size:21px;font-weight:650}
header p{margin:4px 0 0;font-size:13px;opacity:.9}
.bar{background:#fff;border-bottom:1px solid #dbe4ee;padding:10px 24px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.crumb{font-size:14px;color:#5b6e84}.crumb b{color:#16456e}.crumb a{color:#1f6fb2;cursor:pointer;text-decoration:underline}
.spacer{flex:1}
button{font:inherit;font-size:13px;padding:6px 12px;border:1px solid #c2d2e2;border-radius:6px;background:#fff;color:#294159;cursor:pointer}
button:hover{background:#eaf3fb}button.pri{background:#1f6fb2;border-color:#1f6fb2;color:#fff}
input{font:inherit;font-size:13px;padding:6px 11px;border:1px solid #c2d2e2;border-radius:6px;min-width:210px}
.tip{background:#fff8e6;border-bottom:1px solid #f0dfae;padding:7px 24px;font-size:12.5px;color:#7a5a12}
.tip b{color:#a8640a}
.wrap{display:flex;gap:12px;padding:12px;height:calc(100vh - 172px);min-height:520px}
.canvas{flex:1;min-width:0;background:#fff;border:1px solid #dbe4ee;border-radius:10px;position:relative;overflow:hidden}
#g{width:100%;height:100%;display:block;background:radial-gradient(circle at 50% 42%,#fff,#f3f7fb);cursor:grab;touch-action:none}
#g.drag{cursor:grabbing}
aside{width:330px;flex:none;background:#fff;border:1px solid #dbe4ee;border-radius:10px;padding:14px;overflow:auto}
aside h3{margin:0 0 8px;font-size:16px;color:#16456e}
.kv{font-size:13px;color:#5b6e84;margin:3px 0}
.badge{display:inline-block;font-size:11.5px;padding:2px 8px;border-radius:11px;background:#eaf2fa;color:#2b6a9c;margin:3px 5px 0 0}
.nb{list-style:none;padding:0;margin:8px 0 0}
.nb li{font-size:13px;padding:8px 9px;border:1px solid #e2ebf3;border-radius:7px;margin-bottom:6px;cursor:pointer;background:#fbfdff}
.nb li:hover{border-color:#1f6fb2;background:#eef6fd}
.nb small{display:block;color:#8494a6;font-size:11.5px}
.hint{font-size:12.5px;color:#8494a6}
#hits div{font-size:13px;padding:5px 8px;cursor:pointer;border-bottom:1px solid #eef2f6}
#hits div:hover{background:#eef6fd}
/* SVG */
.cno{font-size:17px;font-weight:700;fill:#fff;text-anchor:middle;pointer-events:none}
.cname{font-size:12px;font-weight:600;fill:#26405a;text-anchor:middle;pointer-events:none}
.cnum{font-size:11px;fill:#7b8ea1;text-anchor:middle;pointer-events:none}
.chap{cursor:pointer}.chap:hover circle{stroke:#16456e;stroke-width:4}
.tnode{cursor:pointer}.tnode:hover circle{stroke:#16456e;stroke-width:3}
.tlabel{font-size:14px;font-weight:600;fill:#2b4055;text-anchor:middle;pointer-events:none}
.tcount{font-size:12px;fill:#8494a6;text-anchor:middle;pointer-events:none}
.unode{cursor:pointer}.unode:hover circle{stroke:#16456e;stroke-width:2.5}
.ulabel{font-size:11px;fill:#3d5065;text-anchor:middle;pointer-events:none}
.link{stroke:#b4c4d5;stroke-width:1.4;stroke-opacity:.9}
.link.hot{stroke:#e2603f;stroke-width:2.8;stroke-opacity:1}
.elabel{font-size:11px;fill:#c0392b;text-anchor:middle;pointer-events:none}
.center-ring{fill:none;stroke:#e2603f;stroke-width:2;stroke-dasharray:4 3}
@media(max-width:900px){.wrap{flex-direction:column;height:auto}.canvas{height:68vh}aside{width:100%;max-height:40vh}}
</style>
</head>
<body>
<header>
  <h1>知识图谱与关联可视化 · 世界设计史</h1>
  <p>__NODES__ 条知识元 · __EDGES__ 条知识关系 · __TYPES__ 类实体 · __CHAPTERS__ 章（已落盘）</p>
</header>
<div class="bar">
  <span class="crumb" id="crumb"></span>
  <span class="spacer"></span>
  <button id="back" class="pri">← 返回全书</button>
  <input id="q" placeholder="搜索知识元名称，回车定位">
</div>
<div class="tip"><b>操作：</b>点章节 → 点类型 → 点知识元看关系邻居；按住画面拖动 = 平移，滚轮 = 缩放。若在预览面板里点不动，请打开在线交互版或用浏览器打开本文件。</div>
<div class="wrap">
  <div class="canvas"><svg id="g" viewBox="0 0 1000 840" preserveAspectRatio="xMidYMid meet">
    <g id="viewport">
      <!-- 第 1 层预渲染：脚本未加载时也能看到完整全书图谱 -->
__STATIC_L1__
    </g>
  </svg></div>
  <aside id="detail">
    <h3>节点详情</h3>
    <p class="hint" id="detailhint">点击彩色节点，这里显示标题、类型、章节、证据行数与全部关系邻居（邻居可继续点击）。</p>
    <div id="hits"></div>
  </aside>
</div>
<script>window.DATA=__DATA__;</script>
<script>
(function(){
'use strict';
var D=window.DATA, CH=D.chapters, TY=D.types, svg=document.getElementById('g'),
    vp=document.getElementById('viewport'), crumb=document.getElementById('crumb'),
    back=document.getElementById('back'), detail=document.getElementById('detail'),
    hint=document.getElementById('detailhint'), hits=document.getElementById('hits'),
    q=document.getElementById('q');
var level='l1', curCh=null, curTy=null, view={x:0,y:0,w:1000,h:840}, drag=null, moved=0;
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
function color(ty){return (TY[ty]&&TY[ty].color)||'#2e86ab';}
function zh(ty){return (TY[ty]&&TY[ty].zh)||ty;}
function nodeById(id){for(var i=0;i<CH.length;i++){var a=CH[i].nodes;for(var j=0;j<a.length;j++)if(a[j].id===id)return a[j];}return null;}
function apply(){svg.setAttribute('viewBox',[view.x,view.y,view.w,view.h].join(' '));}
function reset(){view={x:0,y:0,w:1000,h:840};apply();}
function setCrumb(){
  var h='<a data-go="l1">全书</a>';
  if(curCh)h+=' / <a data-go="l2">第'+curCh.n+'章 '+esc(curCh.name)+'</a>';
  if(curTy)h+=' / <b>'+esc(zh(curTy))+'</b>';
  if(level==='l4')h+=' / <b>知识元</b>';
  crumb.innerHTML=h;
  Array.prototype.forEach.call(crumb.querySelectorAll('a'),function(a){a.onclick=function(){go(a.getAttribute('data-go'));};});
}
function circle(x,y,r,fill,cls,attr){return '<circle class="'+cls+'" cx="'+x.toFixed(1)+'" cy="'+y.toFixed(1)+'" r="'+r.toFixed(1)+'" fill="'+fill+'" '+(attr||'')+'/>';}
function drawL1(){
  level='l1';curCh=null;curTy=null;vp.innerHTML=__STATIC_L1_JS__;reset();setCrumb();
  Array.prototype.forEach.call(vp.querySelectorAll('.chap'),function(el){el.onclick=function(){openCh(+el.getAttribute('data-n'));};});
  showHint();
}
function openCh(n){
  curCh=CH[n-1];curTy=null;level='l2';var list=curCh.nodes;
  var groups={};list.forEach(function(x){(groups[x.ty]=groups[x.ty]||[]).push(x);});
  var keys=Object.keys(groups).sort(function(a,b){return groups[b].length-groups[a].length;});
  var cx=500,cy=420,R=Math.min(300,60+keys.length*26),out=[];
  keys.forEach(function(k,i){
    var a=2*Math.PI*i/keys.length-Math.PI/2,x=cx+R*Math.cos(a),y=cy+R*Math.sin(a);
    var c=groups[k].length,r=20+Math.min(c,300)/300*14;
    out.push('<g class="tnode" data-ty="'+k+'">'+circle(x,y,r,color(k),'tnode')+
      '<text class="tlabel" x="'+x.toFixed(1)+'" y="'+(y+5).toFixed(1)+'">'+esc(zh(k))+'</text>'+
      '<text class="tcount" x="'+x.toFixed(1)+'" y="'+(y+r+20).toFixed(1)+'">'+c+' 条</text></g>');
  });
  vp.innerHTML=out.join('');reset();setCrumb();showHint();
  Array.prototype.forEach.call(vp.querySelectorAll('.tnode'),function(el){el.onclick=function(){openTy(el.getAttribute('data-ty'));};});
}
function openTy(ty){
  curTy=ty;level='l3';
  var list=curCh.nodes.filter(function(x){return x.ty===ty;});
  var cols=Math.ceil(Math.sqrt(list.length*1.6)),gapX=760/Math.max(cols,1),gapY=gapX;
  var top=420-(Math.ceil(list.length/cols)-1)*gapY/2,out=[];
  list.forEach(function(n,i){
    var x=140+(i%cols)*gapX, y=top+Math.floor(i/cols)*gapY;
    out.push('<g class="unode" data-id="'+esc(n.id)+'">'+circle(x,y,9,color(n.ty),'unode')+
      '<text class="ulabel" x="'+x.toFixed(1)+'" y="'+(y+22).toFixed(1)+'">'+esc(n.t.length>9?n.t.slice(0,8)+'…':n.t)+'</text></g>');
  });
  vp.innerHTML=out.join('');reset();setCrumb();showHint();
  Array.prototype.forEach.call(vp.querySelectorAll('.unode'),function(el){el.onclick=function(){focusNode(el.getAttribute('data-id'));};});
}
function focusNode(id){
  var n=nodeById(id);if(!n)return;level='l4';setCrumb();
  var nb=n.nb||[],cx=500,cy=420,R=Math.min(300,90+nb.length*28),out=[];
  nb.forEach(function(e,i){var a=2*Math.PI*i/Math.max(nb.length,1)-Math.PI/2,x=cx+R*Math.cos(a),y=cy+R*Math.sin(a);
    out.push('<line class="link" x1="'+cx+'" y1="'+cy+'" x2="'+x.toFixed(1)+'" y2="'+y.toFixed(1)+'"/>');
    out.push('<text class="elabel" x="'+((cx+x)/2).toFixed(1)+'" y="'+((cy+y)/2-6).toFixed(1)+'">'+esc(e.p)+'</text>');
    out.push('<g class="unode" data-id="'+esc(e.id)+'">'+circle(x,y,15,'#8aa7c4','unode')+
      '<text class="ulabel" x="'+x.toFixed(1)+'" y="'+(y+29).toFixed(1)+'">'+esc((nodeById(e.id)||{t:e.id}).t.slice(0,12))+'</text></g>');
  });
  out.push('<circle class="center-ring" cx="'+cx+'" cy="'+cy+'" r="30"/>');
  out.push(circle(cx,cy,22,color(n.ty),'unode'));
  out.push('<text class="tlabel" x="'+cx+'" y="'+(cy+5)+'">'+esc(n.t.slice(0,10))+'</text>');
  vp.innerHTML=out.join('');reset();
  Array.prototype.forEach.call(vp.querySelectorAll('.unode'),function(el){el.onclick=function(){focusNode(el.getAttribute('data-id'));};});
  showDetail(n);
}
function showHint(){detail.innerHTML='<h3>节点详情</h3><p class="hint" id="detailhint">点击彩色节点，这里显示标题、类型、章节、证据行数与全部关系邻居（邻居可继续点击）。</p><div id="hits"></div>';hint=document.getElementById('detailhint');hits=document.getElementById('hits');}
function showDetail(n){
  var ch=(n.id&&D.chapters||[]);var chapter='—';
  for(var i=0;i<CH.length;i++){if(CH[i].nodes.indexOf(n)>=0){chapter='第'+CH[i].n+'章 '+CH[i].name;break;}}
  detail.innerHTML='<h3>'+esc(n.t)+'</h3>'+
    '<div class="kv">类型：<span class="badge" style="background:'+color(n.ty)+';color:#fff">'+esc(zh(n.ty))+'</span></div>'+
    '<div class="kv">章节：'+esc(chapter)+'</div>'+
    '<div class="kv">证据行：'+n.ev+' 条</div>'+
    '<div class="kv">关系邻居：'+((n.nb||[]).length)+' 条</div>'+
    '<h3 style="margin-top:14px;font-size:14px">关系邻居（可点击）</h3>'+
    '<ul class="nb">'+(n.nb||[]).map(function(e){var o=nodeById(e.id);return '<li data-id="'+esc(e.id)+'"><b>'+esc(o?o.t:e.id)+'</b><small>'+esc(e.p)+'</small></li>';}).join('')+'</ul>';
  Array.prototype.forEach.call(detail.querySelectorAll('.nb li'),function(el){el.onclick=function(){focusNode(el.getAttribute('data-id'));};});
}
function go(target){if(target==='l1')drawL1();else if(target==='l2')openCh(curCh.n);}
back.onclick=function(){if(level==='l4'){go(curTy?'l2':'l1');}else if(level==='l3'){openCh(curCh.n);}else if(level==='l2'){drawL1();}else{drawL1();}};
q.addEventListener('keydown',function(e){if(e.keyCode!==13)return;var v=q.value.trim().toLowerCase();if(!v)return;
  var found=null;for(var i=0;i<CH.length&&!found;i++)for(var j=0;j<CH[i].nodes.length;j++)if(CH[i].nodes[j].t.toLowerCase().indexOf(v)>=0){found=CH[i].nodes[j];break;}
  if(found){focusNode(found.id);}else{alert('未找到：'+q.value);}});
svg.addEventListener('wheel',function(e){e.preventDefault();var f=e.deltaY<0?0.86:1.16,nw=Math.min(2400,Math.max(8,view.w*f)),nh=nw*view.h/view.w;
  var k=(view.w-nw)/view.w,t=svg.getBoundingClientRect(),px=(e.clientX-t.left)/t.width,py=(e.clientY-t.top)/t.height;
  view.x+=k*view.w*px;view.y+=(view.h-nh)/view.h*view.h*py;view.w=nw;view.h=nh;apply();},{passive:false});
svg.addEventListener('mousedown',function(e){if(e.button!==0)return;drag={x:e.clientX,y:e.clientY,v:{x:view.x,y:view.y}};moved=0;svg.classList.add('drag');});
window.addEventListener('mousemove',function(e){if(!drag)return;var t=svg.getBoundingClientRect(),d=drag;
  var dx=(e.clientX-d.x)/t.width*view.w,dy=(e.clientY-d.y)/t.height*view.h;
  if(Math.abs(e.clientX-d.x)+Math.abs(e.clientY-d.y)>5)moved=1;
  view.x=d.v.x-dx;view.y=d.v.y-dy;apply();});
window.addEventListener('mouseup',function(){svg.classList.remove('drag');drag=null;});
svg.addEventListener('touchstart',function(e){if(e.touches.length!==1)return;drag={x:e.touches[0].clientX,y:e.touches[0].clientY,v:{x:view.x,y:view.y}};},{passive:true});
svg.addEventListener('touchmove',function(e){if(!drag)return;var t=svg.getBoundingClientRect(),p=e.touches[0];
  view.x=drag.v.x-(p.clientX-drag.x)/t.width*view.w;view.y=drag.v.y-(p.clientY-drag.y)/t.height*view.h;apply();},{passive:true});
svg.addEventListener('touchend',function(){drag=null;});
// 初始：把预渲染的章节节点接上点击事件（不重绘，保证脚本被禁时仍可见）
Array.prototype.forEach.call(vp.querySelectorAll('.chap'),function(el){el.onclick=function(){openCh(+el.getAttribute('data-n'));};});
setCrumb();
})();
</script>
</body>
</html>
'''

html = (TPL.replace('__DATA__', data_js)
        .replace('__STATIC_L1__', STATIC_L1)
        .replace('__STATIC_L1_JS__', json.dumps(STATIC_L1, ensure_ascii=False))
        .replace('__NODES__', str(meta['nodes']))
        .replace('__EDGES__', str(meta['edges']))
        .replace('__TYPES__', str(len(types)))
        .replace('__CHAPTERS__', str(len(chapters))))

for out in (ROOT / '知识图谱.html', ROOT / 'docs' / 'knowledge-graph.html'):
    out.write_text(html, encoding='utf-8')
    print('written', out.relative_to(ROOT), len(html.encode('utf-8')), 'bytes')
print('OK chapters=%d nodes=%d edges=%d' % (len(chapters), meta['nodes'], meta['edges']))
