# -*- coding: utf-8 -*-
"""生成「自包含单文件」交互式知识图谱：数据 / CSS / JS 全部内联。

产物：
  知识图谱.html                （仓库根目录，双击 file:// 即可交互）
  docs/knowledge-graph.html    （GitHub Pages 在线入口，内容相同）
复现：cd 系统源码 && python 05-scripts/build_graph_standalone.py
设计要点：零外部依赖（不 fetch、不 import、不加载 CDN），因此 file:// 双击、
预览面板 iframe、GitHub Pages 三种环境行为一致；带 #selftest 可做自动化交互自检。
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'docs' / 'data' / 'graph-data.js'
SITE = 'https://yudaoshan05-maker.github.io/world-design-history/'

raw = SRC.read_text(encoding='utf-8')
assert raw.startswith('window.GRAPH=')
G = json.loads(raw[len('window.GRAPH='):].rstrip().rstrip(';'))

# 精简：坐标保留 3 位小数，节点字段只留页面要用的
layout = {k: [round(v[0], 3), round(v[1], 3)] for k, v in G['layout'].items()}
nodes = []
for n in G['nodes']:
    nodes.append({
        'id': n['id'], 't': n['t'], 'ty': n['ty'], 'st': n.get('st') or '',
        'd': n.get('d', 0), 'c': n.get('c', -1), 'ev': n.get('ev', 0),
        'ch': n.get('ch') or [], 'u': n.get('u') or '',
    })
payload = {
    'meta': G['meta'], 'types': G['types'], 'nodes': nodes,
    'edges': G['edges'], 'layout': layout, 'components': G['components'],
    'site': SITE,
}
data_js = json.dumps(payload, ensure_ascii=False, separators=(',', ':'))
data_js = data_js.replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')

TPL = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>知识图谱 · 设计史论知识库（可交互）</title>
<style>
*{box-sizing:border-box}
body{margin:0;font:14px/1.6 -apple-system,"Segoe UI","Microsoft YaHei",sans-serif;color:#23303d;background:#f4f7fa}
a{color:#1f6fb2;text-decoration:none}a:hover{text-decoration:underline}
header{background:linear-gradient(110deg,#1f4e79,#2e86ab);color:#fff;padding:14px 22px}
header h1{margin:0;font-size:19px;font-weight:650}
header p{margin:3px 0 0;font-size:12px;opacity:.88}
.howto{background:#fff8e6;border-bottom:1px solid #f0dfae;padding:8px 22px;font-size:12.5px;color:#7a5a12}
.howto b{color:#a8640a}
.wrap{display:flex;gap:12px;padding:12px;height:calc(100vh - 108px);min-height:520px}
.left{flex:1;min-width:0;display:flex;flex-direction:column;gap:8px}
.panel{background:#fff;border:1px solid #dde5ee;border-radius:8px}
.tools{padding:8px 10px;display:flex;flex-wrap:wrap;gap:6px;align-items:center}
button{font:inherit;font-size:12.5px;padding:5px 10px;border:1px solid #c8d6e5;border-radius:5px;background:#fff;color:#2b4055;cursor:pointer}
button:hover{background:#eef5fb}button.on{background:#1f6fb2;border-color:#1f6fb2;color:#fff}
input{font:inherit;font-size:12.5px;padding:5px 9px;border:1px solid #c8d6e5;border-radius:5px;min-width:190px}
#legend{display:flex;flex-wrap:wrap;gap:5px;padding:0 10px 8px}
.lg{font-size:11.5px;padding:3px 7px;border:1px solid #d5e0ec;border-radius:12px;cursor:pointer;user-select:none;background:#fff}
.lg i{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:5px;vertical-align:-1px}
.lg.off{opacity:.35;text-decoration:line-through}
.stage{flex:1;min-height:0;position:relative;overflow:hidden}
#g{width:100%;height:100%;display:block;background:radial-gradient(circle at 50% 40%,#fff,#f7fafc);cursor:grab;touch-action:none}
#g.dragging{cursor:grabbing}
.comp{fill:rgba(31,110,178,.025);stroke:#c3d3e4;stroke-width:.06;stroke-dasharray:.5 .35}
.comp-t{fill:#8a9aad}
.link{stroke:#b4c4d5;stroke-width:.06;stroke-opacity:.85}
.link.hot{stroke:#e2603f;stroke-width:.18;stroke-opacity:1}
.link.dim{stroke-opacity:.08}
.dot{cursor:pointer;stroke:#fff;stroke-width:.04}
.dot:hover{stroke:#1f4e79;stroke-width:.1}
.dot.dim{opacity:.13}.dot.nb{stroke:#e2603f;stroke-width:.12}
.dot.sel{stroke:#c0392b;stroke-width:.16}
.dot.hit{stroke:#111;stroke-width:.3}
.lab{fill:#3d5065;pointer-events:none;user-select:none;paint-order:stroke;stroke:#fff;stroke-width:.02}
.lab.dim{opacity:.06}
#status{font-size:12px;color:#61738a;padding:5px 10px;background:#fff;border:1px solid #dde5ee;border-radius:8px}
aside{width:320px;flex:none;overflow:auto;padding:12px}
aside h3{margin:0 0 8px;font-size:15px;color:#1f4e79}
.kv{font-size:12.5px;color:#5a6b7f;margin:2px 0}
.badge{display:inline-block;font-size:11px;padding:2px 7px;border-radius:10px;background:#eaf2fa;color:#2b6a9c;margin:2px 4px 2px 0}
.rel{list-style:none;padding:0;margin:6px 0}
.rel li{font-size:12.5px;padding:7px 8px;border:1px solid #e4ebf3;border-radius:6px;margin-bottom:5px;cursor:pointer;background:#fbfdff}
.rel li:hover{border-color:#1f6fb2;background:#f0f7fd}
.rel small{color:#7a8a9c;display:block}
.hint{font-size:12px;color:#7a8a9c}
#hits{max-height:190px;overflow:auto;margin-top:6px}
#hits div{font-size:12.5px;padding:4px 7px;cursor:pointer;border-bottom:1px solid #eef2f6}
#hits div:hover{background:#eef5fb}
table{width:100%;border-collapse:collapse;font-size:12.5px;background:#fff}
th,td{border:1px solid #e2e9f0;padding:6px 8px;text-align:left}th{background:#f2f6fa}
.hidden{display:none!important}
#diag{font-size:11px;color:#2e7d32;word-break:break-all}
@media(max-width:900px){.wrap{flex-direction:column;height:auto}aside{width:100%}.stage{height:60vh}}
</style>
</head>
<body>
<header>
  <h1>知识图谱与关联可视化 · 设计史论知识库</h1>
  <p>7739 条知识元 · 313 条知识关系 · 15 类实体 · 7434 个连通分量 · 单文件离线可交互版（默认显示关系最密集的核心网络）</p>
</header>
<div class="howto">
  <b>这是可交互页面：</b>鼠标滚轮 = 缩放　·　按住画面拖动 = 平移　·　<b>点击任意节点</b> = 右侧显示该知识元的关联关系　·　点击类型图例 = 显示/隐藏该类　·　搜索框 = 定位知识元。若在预览面板里点不动，请用浏览器直接打开本文件（双击 <code>知识图谱.html</code>），或打开<a href="__SITE__knowledge-graph.html" target="_blank">在线交互版</a>。
</div>
<div class="wrap">
  <div class="left">
    <div class="panel">
      <div class="tools">
        <button data-mode="connected">关系网络（384）</button>
        <button data-mode="largest" class="on">核心关系网络（__LARGEST__）</button>
        <button data-mode="all">全部节点（7739）</button>
        <button id="reset">重置视图</button>
        <button id="labels" class="on">节点标签</button>
        <button data-tab="table">关系表（313 条）</button>
        <input id="q" placeholder="搜索知识元名称 / slug，回车定位">
      </div>
      <div id="legend"></div>
    </div>
    <div class="panel stage">
      <svg id="g" preserveAspectRatio="xMidYMid meet" viewBox="0 0 100 100">
        <g id="boxes"></g><g id="links"></g><g id="dots"></g><g id="labels-g"></g>
      </svg>
    </div>
    <div id="status">正在初始化…</div>
  </div>
  <aside class="panel" id="detail">
    <h3>节点详情</h3>
    <p class="hint">点击左侧任意彩色节点，这里会显示它的标题、类型、章节、证据行数，以及全部关联关系（谓词 + 对端知识元）。关联关系也可点击，可跳到对端节点。</p>
    <div id="hits"></div>
    <div id="diag" class="hidden"></div>
  </aside>
</div>
<div id="table-pane" class="panel hidden" style="margin:0 12px 16px;padding:12px">
  <h3 style="margin:0 0 8px;color:#1f4e79">全部知识关系（313 条）</h3>
  <div class="tools" style="padding:0 0 8px"><input id="rq" placeholder="筛选谓词 / 知识元名称"><span class="hint">显示 <b id="rcount">313</b> 条</span></div>
  <table><thead><tr><th>谓词</th><th>谓词 id</th><th>主语</th><th>宾语</th><th>门禁</th></tr></thead><tbody id="rbody"></tbody></table>
</div>
<script>window.GRAPH=__DATA__;</script>
<script>
(function(){
'use strict';
var G=window.GRAPH, M=G.meta, T=G.types, N=G.nodes, E=G.edges, L=G.layout;
var NS='http://www.w3.org/2000/svg';
var svg=document.getElementById('g'), gBoxes=document.getElementById('boxes'),
    gLinks=document.getElementById('links'), gDots=document.getElementById('dots'),
    gLabels=document.getElementById('labels-g'), status=document.getElementById('status'),
    detail=document.getElementById('detail'), diag=document.getElementById('diag');
var idx={}; N.forEach(function(n,i){ idx[n.id]=i; });
var adj={}; N.forEach(function(n){ adj[n.id]=[]; });
E.forEach(function(e){ if(adj[e.s]) adj[e.s].push({e:e,o:e.t,dir:'→'}); if(adj[e.t]) adj[e.t].push({e:e,o:e.s,dir:'←'}); });
var mode='largest', showLabels=true, hidden={}, selected=null, view={x:0,y:0,w:100,h:100}, startView=null;

function el(tag,attrs){ var x=document.createElementNS(NS,tag); for(var k in attrs) x.setAttribute(k,attrs[k]); return x; }
function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];}); }
function titleOf(id){ var i=idx[id]; return i==null?id:N[i].t; }
function color(n){ return (T[n.ty]||{}).color||'#8899aa'; }
function radius(n){ return .18+Math.min(n.d||0,10)*.055; }
function visible(n){
  if(hidden[n.ty]) return false;
  if(mode==='connected') return n.d>0;
  if(mode==='largest') return n.c===M.largest_comp;
  return true;
}
function bbox(list){
  var xs=list.map(function(n){return L[n.id][0];}), ys=list.map(function(n){return L[n.id][1];});
  var x0=Math.min.apply(null,xs), x1=Math.max.apply(null,xs), y0=Math.min.apply(null,ys), y1=Math.max.apply(null,ys);
  var w=Math.max(x1-x0,4), h=Math.max(y1-y0,4), p=Math.max(w,h)*.09;
  return {x:x0-p,y:y0-p,w:w+2*p,h:h+2*p};
}
function fit(list){
  var b=bbox(list); view={x:b.x,y:b.y,w:b.w,h:b.h}; apply();
}
function apply(){
  svg.setAttribute('viewBox',[view.x,view.y,view.w,view.h].join(' '));
  // 文字用「视宽比例」定字号：缩放时屏幕大小恒定，不会一放大就糊成一团
  gLabels.setAttribute('font-size',(view.w*0.0105).toFixed(5));
  gBoxes.setAttribute('font-size',(view.w*0.0085).toFixed(5));
}
function compBoxes(list){
  var groups={};
  list.forEach(function(n){ if(n.c<0) return; var p=L[n.id]; var g=groups[n.c]||(groups[n.c]={x0:p[0],x1:p[0],y0:p[1],y1:p[1],n:0});
    g.x0=Math.min(g.x0,p[0]);g.x1=Math.max(g.x1,p[0]);g.y0=Math.min(g.y0,p[1]);g.y1=Math.max(g.y1,p[1]);g.n++; });
  return groups;
}
var circles={}, lines={}, labels={};
function draw(){
  gBoxes.textContent='';gLinks.textContent='';gDots.textContent='';gLabels.textContent='';
  circles={};lines={};labels={};
  var list=N.filter(visible), allow={}; list.forEach(function(n){allow[n.id]=1;});
  var pad=.9;
  if(mode==='connected'){
    var gr=compBoxes(list);
    Object.keys(gr).forEach(function(c){
      var g=gr[c]; if(g.n<2) return;
      gBoxes.appendChild(el('rect',{'class':'comp',x:g.x0-pad,y:g.y0-pad,width:(g.x1-g.x0)+2*pad,height:(g.y1-g.y0)+2*pad,rx:.35}));
      var t=el('text',{'class':'comp-t',x:g.x0-pad+.3,y:g.y0-pad+.9});
      t.textContent='C'+(Number(c)+1)+' · '+g.n+' 节点';
      gBoxes.appendChild(t);
    });
  }
  E.forEach(function(e,i){
    if(!allow[e.s]||!allow[e.t]) return;
    var a=L[e.s], b=L[e.t]; if(!a||!b) return;
    var ln=el('line',{'class':'link',x1:a[0],y1:a[1],x2:b[0],y2:b[1]});
    ln.setAttribute('data-i',i);
    var ttl=el('title'); ttl.textContent=e.l+'：'+titleOf(e.s)+' → '+titleOf(e.t); ln.appendChild(ttl);
    gLinks.appendChild(ln); lines[i]=ln;
  });
  list.forEach(function(n){
    var p=L[n.id]; if(!p) return;
    var c=el('circle',{'class':'dot',cx:p[0],cy:p[1],r:radius(n),fill:color(n)});
    c.setAttribute('data-id',n.id);
    var ttl=el('title'); ttl.textContent=n.t+'（'+(T[n.ty]||{}).zh+'，'+n.d+' 条关系）'; c.appendChild(ttl);
    gDots.appendChild(c); circles[n.id]=c;
  });
  if(showLabels){
    list.filter(function(n){return n.d>=2;}).sort(function(a,b){return b.d-a.d;}).slice(0,12)
      .forEach(function(n){ var p=L[n.id];
        var t=el('text',{'class':'lab',x:p[0]+radius(n)+.09,y:p[1]+.09});
        t.textContent=n.t.length>11?n.t.slice(0,11)+'…':n.t;
        gLabels.appendChild(t); labels[n.id]=t;
      });
  }
  status.textContent='当前视图：'+list.length+' 个节点 / '+Object.keys(lines).length+' 条边　·　滚轮缩放 · 按住拖拽 · 点击节点看关联';
  apply();
}
function clearHi(){
  Object.keys(circles).forEach(function(k){circles[k].classList.remove('dim','nb','sel');});
  Object.keys(lines).forEach(function(k){lines[k].classList.remove('dim','hot');});
  Object.keys(labels).forEach(function(k){labels[k].classList.remove('dim');});
}
function focus(id){
  svg.setAttribute('viewBox',view.x+' '+view.y+' '+view.w+' '+view.h);
  var p=L[id]; if(!p) return;
  var w=Math.min(Math.max(view.w*.42,3),view.w), h=w*view.h/view.w;
  view={x:p[0]-w/2,y:p[1]-h/2,w:w,h:h}; apply();
}
function select(id){
  selected=id; clearHi();
  var n=N[idx[id]]; if(!n) return;
  var near={}; near[id]=1;
  (adj[id]||[]).forEach(function(r){ near[r.o]=1; if(circles[r.o]) circles[r.o].classList.add('nb');
    var ei=E.indexOf(r.e); if(lines[ei]) lines[ei].classList.add('hot'); });
  Object.keys(circles).forEach(function(k){ if(!near[k]) circles[k].classList.add('dim'); });
  Object.keys(lines).forEach(function(k){ if(!lines[k].classList.contains('hot')) lines[k].classList.add('dim'); });
  Object.keys(labels).forEach(function(k){ if(!near[k]) labels[k].classList.add('dim'); });
  if(circles[id]) circles[id].classList.add('sel');
  var rels=(adj[id]||[]).map(function(r){
    return '<li data-go="'+esc(r.o)+'">'+esc(r.dir)+' <b>'+esc(r.e.l)+'</b> '+esc(titleOf(r.o))+
           '<small>'+esc(r.e.p)+' · '+esc(r.e.st)+' · 点此跳到该节点</small></li>';
  }).join('');
  detail.innerHTML='<h3>'+esc(n.t)+'</h3>'+
    '<div><span class="badge">'+esc((T[n.ty]||{}).zh)+' / '+esc(n.ty)+'</span>'+
    '<span class="badge">'+esc(n.st||'未标子类型')+'</span>'+
    '<span class="badge">'+esc(n.ch.join('、')||'未标章节')+'</span></div>'+
    '<p class="kv">证据行数：<b>'+n.ev+'</b>　关联关系：<b>'+(adj[id]||[]).length+'</b> 条　度数：'+n.d+'</p>'+
    '<p class="kv"><code>'+esc(n.id)+'</code></p>'+
    '<p><a href="'+G.site+esc(n.u)+'" target="_blank">打开该知识元单元页 →</a></p>'+
    '<h3 style="margin-top:14px">关联关系（'+(adj[id]||[]).length+' 条）</h3>'+
    (rels?'<ul class="rel">'+rels+'</ul>':'<p class="hint">暂无关系边（证据不足者不立边）。</p>')+
    '<div id="hits"></div><div id="diag" class="hidden">'+diag.textContent+'</div>';
  detail.querySelectorAll('[data-go]').forEach(function(li){ li.addEventListener('click',function(){ focus(li.getAttribute('data-go')); select(li.getAttribute('data-go')); }); });
  status.textContent='已选中：'+n.t+'　·　'+ (adj[id]||[]).length +' 条关联关系（右侧可点击跳转）';
}
function resetHi(){ clearHi(); selected=null;
  detail.innerHTML='<h3>节点详情</h3><p class="hint">点击左侧任意彩色节点，这里会显示它的标题、类型、章节、证据行数，以及全部关联关系。</p><div id="hits"></div><div id="diag" class="hidden">'+diag.textContent+'</div>';
}
function zoomAt(e,factor){
  var m=svg.getScreenCTM(); if(!m) return;
  var p=svg.createSVGPoint(); p.x=e.clientX; p.y=e.clientY;
  var u=p.matrixTransform(m.inverse());
  var nw=Math.min(Math.max(view.w/factor,1.2),3000), ratio=nw/view.w, nh=view.h*ratio;
  view.x=u.x-(u.x-view.x)*ratio; view.y=u.y-(u.y-view.y)*ratio; view.w=nw; view.h=nh; apply();
}
svg.addEventListener('wheel',function(e){ e.preventDefault(); zoomAt(e, e.deltaY<0?1.18:1/1.18); },{passive:false});
var drag=null;
svg.addEventListener('mousedown',function(e){ if(e.button!==0) return; drag={x:e.clientX,y:e.clientY,v:{x:view.x,y:view.y},moved:0}; svg.classList.add('dragging'); });
window.addEventListener('mousemove',function(e){
  if(!drag) return;
  var m=svg.getScreenCTM(); if(!m||!m.a) return;
  var dx=(e.clientX-drag.x)/m.a, dy=(e.clientY-drag.y)/m.d;
  drag.moved=Math.max(drag.moved,Math.abs(e.clientX-drag.x)+Math.abs(e.clientY-drag.y));
  view.x=drag.v.x-dx; view.y=drag.v.y-dy; apply();
});
window.addEventListener('mouseup',function(){ svg.classList.remove('dragging'); if(drag&&drag.moved>5) suppress=true; drag=null; setTimeout(function(){suppress=false;},60); });
var suppress=false;
// 触屏平移
svg.addEventListener('touchstart',function(e){ if(e.touches.length!==1) return; var t=e.touches[0]; drag={x:t.clientX,y:t.clientY,v:{x:view.x,y:view.y},moved:0}; },{passive:true});
svg.addEventListener('touchmove',function(e){ if(!drag) return; var t=e.touches[0], m=svg.getScreenCTM(); if(!m||!m.a) return;
  view.x=drag.v.x-(t.clientX-drag.x)/m.a; view.y=drag.v.y-(t.clientY-drag.y)/m.d; apply(); e.preventDefault(); },{passive:false});
svg.addEventListener('touchend',function(){ drag=null; });
svg.addEventListener('click',function(e){
  if(suppress) return;
  var c=e.target.closest?e.target.closest('circle.dot'):null;
  if(!c) return;
  select(c.getAttribute('data-id'));
});
document.querySelectorAll('[data-mode]').forEach(function(b){ b.addEventListener('click',function(){
  document.querySelectorAll('[data-mode]').forEach(function(x){x.classList.remove('on');}); b.classList.add('on');
  mode=b.getAttribute('data-mode'); resetHi(); draw(); fit(N.filter(visible));
});});
document.getElementById('reset').addEventListener('click',function(){ resetHi(); fit(N.filter(visible)); });
document.getElementById('labels').addEventListener('click',function(){ showLabels=!showLabels; this.classList.toggle('on',showLabels); draw(); });
var lg=document.getElementById('legend');
Object.keys(T).forEach(function(k){
  var b=document.createElement('span'); b.className='lg'; b.innerHTML='<i style="background:'+T[k].color+'"></i>'+esc(T[k].zh)+' '+T[k].count;
  b.addEventListener('click',function(){ hidden[k]=!hidden[k]; b.classList.toggle('off',!!hidden[k]); draw(); }); lg.appendChild(b);
});
var qi=document.getElementById('q');
function doSearch(){
  var s=qi.value.trim().toLowerCase(); if(!s) return;
  var hits=N.filter(function(n){ return n.t.toLowerCase().indexOf(s)>=0||n.id.toLowerCase().indexOf(s)>=0; }).slice(0,40);
  Object.keys(circles).forEach(function(k){circles[k].classList.remove('hit');});
  hits.forEach(function(n){ if(circles[n.id]) circles[n.id].classList.add('hit'); });
  var box=document.getElementById('hits');
  box.innerHTML='<p class="hint">搜索「'+esc(qi.value)+'」命中 '+hits.length+' 条（最多列 40）：</p>'+
    hits.map(function(n){return '<div data-id="'+esc(n.id)+'">'+esc(n.t)+' <small>'+esc((T[n.ty]||{}).zh)+'</small></div>';}).join('');
  box.querySelectorAll('[data-id]').forEach(function(d){ d.addEventListener('click',function(){ focus(d.getAttribute('data-id')); select(d.getAttribute('data-id')); }); });
  if(hits.length){ focus(hits[0].id); status.textContent='搜索命中 '+hits.length+' 条，已定位到「'+hits[0].t+'」'; }
}
qi.addEventListener('input',doSearch);
qi.addEventListener('keydown',function(e){ if(e.key==='Enter') doSearch(); });
// 关系表
var rb=document.getElementById('rbody');
function renderTable(f){
  f=(f||'').toLowerCase(); var rows=E.filter(function(e){ return !f||(e.l+e.p+titleOf(e.s)+titleOf(e.t)).toLowerCase().indexOf(f)>=0; });
  rb.innerHTML=rows.map(function(e){return '<tr><td>'+esc(e.l)+'</td><td><code>'+esc(e.p)+'</code></td><td>'+esc(titleOf(e.s))+'</td><td>'+esc(titleOf(e.t))+'</td><td>'+esc(e.st)+'</td></tr>';}).join('');
  document.getElementById('rcount').textContent=rows.length;
}
document.getElementById('rq').addEventListener('input',function(){renderTable(this.value);});
document.querySelector('[data-tab="table"]').addEventListener('click',function(){
  var p=document.getElementById('table-pane'); p.classList.toggle('hidden');
  this.textContent=p.classList.contains('hidden')?'关系表（313 条）':'收起关系表';
  if(!p.classList.contains('hidden')) p.scrollIntoView({behavior:'smooth'});
});
renderTable('');
// 启动
draw(); fit(N.filter(visible));
// 自检：派发真实事件，验证点击 / 滚轮缩放 / 拖拽平移是否真的生效
if(location.hash.indexOf('selftest')>=0){
  setTimeout(function(){
    var w0=view.w, x0=view.x;
    var c=document.querySelector('#dots circle.dot');
    var r=c.getBoundingClientRect(), cx=r.left+r.width/2, cy=r.top+r.height/2;
    svg.dispatchEvent(new WheelEvent('wheel',{deltaY:-240,clientX:cx,clientY:cy,bubbles:true,cancelable:true}));
    c.dispatchEvent(new MouseEvent('click',{bubbles:true,clientX:cx,clientY:cy}));
    svg.dispatchEvent(new MouseEvent('mousedown',{bubbles:true,clientX:cx,clientY:cy,button:0}));
    window.dispatchEvent(new MouseEvent('mousemove',{bubbles:true,clientX:cx+90,clientY:cy+50}));
    window.dispatchEvent(new MouseEvent('mouseup',{bubbles:true,clientX:cx+90,clientY:cy+50}));
    var res={circles:document.querySelectorAll('#dots circle.dot').length,
             links:document.querySelectorAll('#links line.link').length,
             zoom:Math.abs(view.w-w0)>1e-6, pan:Math.abs(view.x-x0)>1e-6,
             detailLen:document.getElementById('detail').innerText.length,
             selected:document.querySelectorAll('#dots circle.sel').length,
             viewBox:svg.getAttribute('viewBox')};
    var d=document.getElementById('diag'); d.className=''; d.textContent='SELFTEST '+JSON.stringify(res);
    status.textContent='自检完成：'+JSON.stringify(res);
  },350);
}
})();
</script>
</body>
</html>
'''

html = (TPL.replace('__DATA__', data_js)
           .replace('__SITE__', SITE)
           .replace('__LARGEST__', str(G['meta']['largest'])))
for out in (ROOT / '知识图谱.html', ROOT / 'docs' / 'knowledge-graph.html'):
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding='utf-8')
    print('written', out.relative_to(ROOT), out.stat().st_size, 'bytes')
