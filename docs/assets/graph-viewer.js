/* 交互式知识图谱查看器：纯原生 JS + SVG，无外部依赖，本地 file:// 亦可用 */
(function () {
  'use strict';
  var G = window.GRAPH;
  if (!G) { document.body.innerHTML = '<p>graph-data.js 未加载</p>'; return; }
  var svg = document.getElementById('graph-svg');
  var NS = 'http://www.w3.org/2000/svg';
  var byId = {};
  G.nodes.forEach(function (n) { byId[n.id] = n; });
  var view = { x: 0, y: 0, w: 100, h: 70 };
  var mode = 'connected';
  var showLabels = false;
  var hiddenTypes = {};
  var nodeEls = {}, textEls = {}, edgeEls = [];
  var drag = null;

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function el(name, attrs) {
    var e = document.createElementNS(NS, name);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    return e;
  }
  function color(n) { return (G.types[n.ty] || { color: '#8A94A6' }).color; }
  function zh(n) { return (G.types[n.ty] || { zh: n.ty }).zh; }
  function radius(n) { return 0.55 + Math.min(n.d || 0, 10) * 0.13; }
  function visible(n) {
    if (hiddenTypes[n.ty]) return false;
    if (mode === 'all') return true;
    if (mode === 'largest') return n.c === G.meta.largest_comp;
    return (n.d || 0) > 0;
  }

  function build() {
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var gBack = el('g', { 'class': 'component-boxes' });
    var gEdge = el('g', { 'class': 'edges' });
    var gNode = el('g', { 'class': 'nodes' });
    var gText = el('g', { 'class': 'labels' });
    svg.appendChild(gBack); svg.appendChild(gEdge); svg.appendChild(gNode); svg.appendChild(gText);
    G.components.forEach(function (c) {
      gBack.appendChild(el('rect', {
        x: c.x - 4.7, y: c.y - 3.7, width: 9.4, height: 7.4, rx: 0.35,
        fill: '#F8FAFC', stroke: '#E6ECF2', 'stroke-width': '0.06'
      }));
      var t = el('text', { x: c.x - 4.35, y: c.y - 3.05, 'class': 'comp-label' });
      t.textContent = 'C' + (c.id + 1) + ' · ' + c.size + ' 节点';
      gBack.appendChild(t);
    });

    G.edges.forEach(function (e, i) {
      var a = G.layout[e.s], b = G.layout[e.t];
      if (!a || !b) return;
      var line = el('line', {
        'class': 'link', x1: a[0], y1: a[1], x2: b[0], y2: b[1],
        'stroke-width': '0.14'
      });
      var t = el('title', {});
      t.textContent = e.l + '：' + (byId[e.s] ? byId[e.s].t : e.s) + ' → ' + (byId[e.t] ? byId[e.t].t : e.t);
      line.appendChild(t);
      gEdge.appendChild(line);
      edgeEls.push({ el: line, data: e });
    });

    G.nodes.forEach(function (n) {
      var p = G.layout[n.id];
      if (!p) return;
      var c = el('circle', {
        'class': 'node', cx: p[0], cy: p[1], r: radius(n),
        fill: color(n), 'stroke-width': '0.08'
      });
      var t = el('title', {}); t.textContent = n.t + '（' + zh(n) + '，度 ' + n.d + '）';
      c.appendChild(t);
      c.addEventListener('click', function (ev) { ev.stopPropagation(); detail(n.id); });
      gNode.appendChild(c);
      nodeEls[n.id] = c;

      var label = el('text', { x: p[0] + radius(n) + 0.18, y: p[1] + 0.28 });
      label.textContent = n.t;
      gText.appendChild(label);
      textEls[n.id] = label;
    });
    applyView();
  }

  function applyView() {
    svg.setAttribute('viewBox', view.x + ' ' + view.y + ' ' + view.w + ' ' + view.h);
    var fs = (view.w / 820) * 12;
    fs = Math.max(0.5, Math.min(fs, 4));
    G.nodes.forEach(function (n) {
      var show = visible(n);
      nodeEls[n.id].style.display = show ? '' : 'none';
      var showLabel = show && !hiddenTypes[n.ty] && (showLabels || mode === 'largest')
        && (mode === 'largest' ? true : (n.d || 0) >= 3);
      textEls[n.id].style.display = showLabel ? '' : 'none';
      textEls[n.id].style.fontSize = fs + 'px';
    });
    edgeEls.forEach(function (o) {
      var a = byId[o.data.s], b = byId[o.data.t];
      o.el.style.display = (a && b && visible(a) && visible(b)) ? '' : 'none';
    });
  }

  function bounds(ids) {
    var xs = [], ys = [];
    ids.forEach(function (id) { var p = G.layout[id]; if (p) { xs.push(p[0]); ys.push(p[1]); } });
    if (!xs.length) return { x: 0, y: 0, w: 100, h: 70 };
    var x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs);
    var y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys);
    var padX = Math.max(4, (x1 - x0) * 0.08), padY = Math.max(4, (y1 - y0) * 0.08);
    var w = (x1 - x0) + padX * 2, h = (y1 - y0) + padY * 2;
    var target = 820 / 640;
    if (w / h < target) w = h * target; else h = w / target;
    return { x: x0 - padX - (w - (x1 - x0 + padX * 2)) / 2, y: y0 - padY - (h - (y1 - y0 + padY * 2)) / 2, w: w, h: h };
  }

  function resetView() {
    var ids;
    if (mode === 'all') ids = G.nodes.map(function (n) { return n.id; });
    else if (mode === 'largest') ids = G.nodes.filter(function (n) { return n.c === G.meta.largest_comp; }).map(function (n) { return n.id; });
    else ids = G.nodes.filter(function (n) { return (n.d || 0) > 0; }).map(function (n) { return n.id; });
    view = bounds(ids);
    applyView();
  }

  function detail(id) {
    var n = byId[id]; if (!n) return;
    var rels = G.edges.filter(function (e) { return e.s === id || e.t === id; });
    var h = '<h3>' + esc(n.t) + '</h3>'
      + '<dl><dt>类型</dt><dd>' + esc(zh(n)) + ' <span class="badge">' + esc(n.ty) + '</span></dd>'
      + '<dt>子类型</dt><dd>' + esc(n.st || '—') + '</dd>'
      + '<dt>证据行</dt><dd>' + (n.ev || 0) + ' 条</dd>'
      + '<dt>章节</dt><dd>' + esc((n.ch || []).join('、') || '—') + '</dd>'
      + '<dt>关联度</dt><dd>' + (n.d || 0) + '</dd>'
      + '<dt>状态</dt><dd>' + esc(n.status || 'active') + '</dd></dl>'
      + '<p><a href="' + esc(n.u) + '">打开知识元单元页 →</a></p>'
      + '<h3>关联关系（' + rels.length + '）</h3>';
    if (!rels.length) h += '<p class="hint">该知识元尚未建立关系边（见报告 4.4「证据不足不立边」）。</p>';
    else {
      h += '<ul>';
      rels.forEach(function (e) {
        var other = e.s === id ? e.t : e.s;
        var o = byId[other];
        h += '<li>' + esc(e.l) + ' → <a href="' + esc(o ? o.u : '#') + '">' + esc(o ? o.t : other) + '</a>'
          + ' <span class="badge ' + esc(e.st) + '">' + esc(e.st) + '</span></li>';
      });
      h += '</ul>';
    }
    document.getElementById('detail').innerHTML = h;
    Object.keys(nodeEls).forEach(function (k) { nodeEls[k].classList.remove('hit'); });
    if (nodeEls[id]) nodeEls[id].classList.add('hit');
  }

  /* 交互：缩放 / 平移 */
  svg.addEventListener('wheel', function (e) {
    e.preventDefault();
    var p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY;
    var q = p.matrixTransform(svg.getScreenCTM().inverse());
    var f = e.deltaY > 0 ? 1.16 : 0.86;
    view.x = q.x - (q.x - view.x) * f; view.y = q.y - (q.y - view.y) * f;
    view.w *= f; view.h *= f;
    applyView();
  }, { passive: false });
  svg.addEventListener('mousedown', function (e) {
    drag = { x: e.clientX, y: e.clientY, vx: view.x, vy: view.y };
    svg.classList.add('dragging');
  });
  window.addEventListener('mousemove', function (e) {
    if (!drag) return;
    var k = view.w / svg.clientWidth;
    view.x = drag.vx - (e.clientX - drag.x) * k;
    view.y = drag.vy - (e.clientY - drag.y) * k;
    svg.setAttribute('viewBox', view.x + ' ' + view.y + ' ' + view.w + ' ' + view.h);
  });
  window.addEventListener('mouseup', function () { drag = null; svg.classList.remove('dragging'); });

  /* 视图模式 */
  Array.prototype.forEach.call(document.querySelectorAll('[data-mode]'), function (b) {
    b.addEventListener('click', function () {
      mode = b.getAttribute('data-mode');
      Array.prototype.forEach.call(document.querySelectorAll('[data-mode]'), function (x) { x.classList.remove('active'); });
      b.classList.add('active');
      resetView();
    });
  });
  document.getElementById('btn-reset').addEventListener('click', resetView);
  var bl = document.getElementById('btn-labels');
  if (bl) bl.addEventListener('click', function () {
    showLabels = !showLabels;
    bl.classList.toggle('active', showLabels);
    applyView();
  });

  /* 类型图例过滤 */
  var legend = document.getElementById('legend');
  Object.keys(G.types).forEach(function (ty) {
    var t = G.types[ty];
    var s = document.createElement('span');
    s.className = 'legend-item';
    s.innerHTML = '<i style="background:' + t.color + '"></i>' + esc(t.zh) + ' (' + t.count + ')';
    s.addEventListener('click', function () {
      hiddenTypes[ty] = !hiddenTypes[ty];
      s.classList.toggle('off', !!hiddenTypes[ty]);
      applyView();
    });
    legend.appendChild(s);
  });

  /* 搜索 */
  document.getElementById('q').addEventListener('input', function (e) {
    var q = e.target.value.trim().toLowerCase();
    var hits = [];
    G.nodes.forEach(function (n) {
      var yes = q && (n.t.toLowerCase().indexOf(q) >= 0 || n.id.toLowerCase().indexOf(q) >= 0);
      nodeEls[n.id].classList.toggle('hit', !!yes);
      if (yes) hits.push(n);
    });
    var info = document.getElementById('q-info');
    info.textContent = q ? ('命中 ' + hits.length + ' 个知识元' + (hits.length === 1 ? '：' + hits[0].t : '')) : '';
    if (hits.length === 1) {
      var p = G.layout[hits[0].id];
      if (p) { view.x = p[0] - view.w / 2; view.y = p[1] - view.h / 2; applyView(); detail(hits[0].id); }
    }
  });

  /* 关系表视图 */
  var tbody = document.getElementById('rel-body');
  function renderTable(filter) {
    filter = (filter || '').toLowerCase();
    var rows = G.edges.filter(function (e) {
      if (!filter) return true;
      return (e.l + ' ' + e.p + ' ' + (byId[e.s] ? byId[e.s].t : e.s) + ' ' + (byId[e.t] ? byId[e.t].t : e.t)).toLowerCase().indexOf(filter) >= 0;
    });
    tbody.innerHTML = rows.map(function (e) {
      var a = byId[e.s], b = byId[e.t];
      return '<tr><td>' + esc(e.l) + '</td><td><code>' + esc(e.p) + '</code></td>'
        + '<td><a href="' + esc(a ? a.u : '#') + '">' + esc(a ? a.t : e.s) + '</a></td>'
        + '<td><a href="' + esc(b ? b.u : '#') + '">' + esc(b ? b.t : e.t) + '</a></td>'
        + '<td><span class="badge ' + esc(e.st) + '">' + esc(e.st) + '</span></td></tr>';
    }).join('');
    document.getElementById('rel-count').textContent = rows.length + ' / ' + G.edges.length;
  }
  document.getElementById('rel-q').addEventListener('input', function (e) { renderTable(e.target.value); });
  renderTable('');

  /* Tab 切换 */
  Array.prototype.forEach.call(document.querySelectorAll('[data-tab]'), function (b) {
    b.addEventListener('click', function () {
      var name = b.getAttribute('data-tab');
      Array.prototype.forEach.call(document.querySelectorAll('[data-tab]'), function (x) { x.classList.remove('active'); });
      b.classList.add('active');
      document.getElementById('tab-graph').classList.toggle('hidden', name !== 'graph');
      document.getElementById('tab-table').classList.toggle('hidden', name !== 'table');
    });
  });

  build();
  resetView();
  var first = G.nodes.filter(function (n) { return (n.d || 0) >= 4; })[0];
  if (first) detail(first.id);
})();
