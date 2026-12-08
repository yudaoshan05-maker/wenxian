/* 索引页通用表格：搜索 / 类型 / 章节 / 子类型筛选 + 分页，无外部依赖 */
(function () {
  'use strict';
  var U = window.UNITS || [];
  var cfg = window.TABLE_CFG || {};
  var base = cfg.base || 'units/';
  var q = document.getElementById('q');
  var ty = document.getElementById('ty');
  var ch = document.getElementById('ch');
  var st = document.getElementById('st');
  var rows = document.getElementById('rows');
  var count = document.getElementById('count');
  var pager = document.getElementById('pager');
  var PAGE = 50, page = 1, filtered = [];

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function uniq(key) {
    var s = {}; U.forEach(function (u) { (u[key] || []).forEach ? (u[key] || []).forEach(function (x) { s[x] = 1; }) : (s[u[key]] = 1); });
    return Object.keys(s).sort();
  }
  function fill(sel, values, label) {
    var opts = ['<option value="">' + label + '</option>'];
    values.forEach(function (v) { opts.push('<option value="' + esc(v) + '">' + esc(v) + '</option>'); });
    sel.innerHTML = opts.join('');
  }
  var qs = new URLSearchParams(location.search);
  var types = Object.keys(window.SITE_TYPES || {}).sort();
  if (!types.length) {
    var s = {}; U.forEach(function (u) { s[u.ty] = 1; }); types = Object.keys(s).sort();
  }
  fill(ty, types, '全部类型');
  fill(ch, uniq('ch'), '全部章节');
  fill(st, (function () { var s = {}; U.forEach(function (u) { if (u.st) s[u.st] = 1; }); return Object.keys(s).sort(); })(), '全部子类型');
  if (cfg.type) ty.value = cfg.type;
  if (cfg.sub) st.value = cfg.sub;
  if (qs.get('type')) ty.value = qs.get('type');
  if (qs.get('sub')) st.value = qs.get('sub');
  if (qs.get('q')) q.value = qs.get('q');

  function apply() {
    var kw = q.value.trim().toLowerCase(), vt = ty.value, vc = ch.value, vs = st.value;
    filtered = U.filter(function (u) {
      if (vt && u.ty !== vt) return false;
      if (vc && (u.ch || []).indexOf(vc) < 0) return false;
      if (vs && u.st !== vs) return false;
      if (kw && (u.t + ' ' + u.id + ' ' + (u.en || '')).toLowerCase().indexOf(kw) < 0) return false;
      return true;
    });
    filtered.sort(function (a, b) { return (b.ev - a.ev) || a.t.localeCompare(b.t, 'zh'); });
    page = 1; render();
  }
  function render() {
    var total = filtered.length, pages = Math.max(1, Math.ceil(total / PAGE));
    if (page > pages) page = pages;
    var slice = filtered.slice((page - 1) * PAGE, page * PAGE);
    rows.innerHTML = slice.map(function (u) {
      return '<tr><td><a href="' + esc(base + u.u) + '">' + esc(u.t) + '</a></td>'
        + '<td>' + esc(u.ty_zh || u.ty) + '</td><td>' + esc(u.st || '—') + '</td>'
        + '<td>' + esc((u.ch || []).join(' ') || '—') + '</td>'
        + '<td style="text-align:right">' + u.ev + '</td>'
        + '<td><code>' + esc(u.id.split('/').pop()) + '</code></td></tr>';
    }).join('') || '<tr><td colspan="6" class="hint">没有匹配的知识元</td></tr>';
    count.textContent = '共 ' + total + ' 条 · 第 ' + page + ' / ' + pages + ' 页（按证据行数降序）';
    pager.innerHTML = '<button id="prev"' + (page <= 1 ? ' disabled' : '') + '>上一页</button>'
      + '<span>' + page + ' / ' + pages + '</span>'
      + '<button id="next"' + (page >= pages ? ' disabled' : '') + '>下一页</button>';
    var p = document.getElementById('prev'), n = document.getElementById('next');
    if (p) p.onclick = function () { page--; render(); window.scrollTo(0, 0); };
    if (n) n.onclick = function () { page++; render(); window.scrollTo(0, 0); };
  }
  [q, ty, ch, st].forEach(function (e) { e.addEventListener('input', apply); e.addEventListener('change', apply); });
  var clr = document.getElementById('clear');
  if (clr) clr.onclick = function () {
    q.value = ''; ty.value = ''; ch.value = ''; st.value = '';
    history.replaceState(null, '', location.pathname); apply();
  };
  apply();
})();
