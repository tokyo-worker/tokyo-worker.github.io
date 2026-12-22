---
layout: default
title: 記事一覧
permalink: /articles/
---

<style>
  .al-bar { display: flex; flex-wrap: wrap; gap: 0.6em; align-items: center; margin: 0.8em 0; }
  .al-bar input[type="search"] { flex: 1 1 16em; max-width: 28em; padding: 0.35em 0.5em; font-size: 1em; }
  .al-bar button { padding: 0.35em 0.8em; font-size: 0.95em; cursor: pointer; }
  #al-count { font-size: 0.95em; }
  #al-wrap { overflow-x: auto; }
  #al-table { width: 100%; border-collapse: collapse; font-size: 0.92em; }
  #al-table th, #al-table td { border: 1px solid #ccc; padding: 0.35em 0.5em; vertical-align: top; text-align: left; }
  #al-table thead tr.al-heads th { background: #f2f2f2; cursor: pointer; white-space: nowrap; user-select: none; }
  #al-table thead tr.al-heads th:hover { background: #e4e4e4; }
  #al-table thead tr.al-heads th .al-arrow { font-size: 0.8em; color: #666; margin-left: 0.2em; }
  #al-table thead tr.al-filters th { background: #fafafa; padding: 0.25em; font-weight: normal; }
  #al-table thead tr.al-filters select, #al-table thead tr.al-filters input { width: 100%; box-sizing: border-box; font-size: 0.9em; min-width: 5em; }
  #al-table td.al-num { text-align: right; white-space: nowrap; }
  #al-table td.al-date { white-space: nowrap; }
</style>

<p>全 {{ site.posts | size }} 本。キーワード検索（スペース区切りで複数語のAND検索）、見出しクリックで並べ替え、見出し下の入力欄・プルダウンで列ごとの絞り込みができます。</p>

<div class="al-bar">
  <input type="search" id="al-search" placeholder="キーワードで検索（著者名・タイトル・タグなど全列が対象）">
  <button type="button" id="al-reset">リセット</button>
  <span id="al-count"></span>
</div>

<div id="al-wrap">
<table id="al-table">
  <thead>
    <tr class="al-heads">
      <th data-type="num">No.</th>
      <th data-type="text">投稿日</th>
      <th data-type="text">記事種別</th>
      <th data-type="text">著者名</th>
      <th data-type="num">発表年度</th>
      <th data-type="text">タイトル</th>
      <th data-type="text">掲載誌・媒体・備考</th>
      <th data-type="text">タグ（分類）</th>
    </tr>
    <tr class="al-filters">
      <th></th>
      <th data-filter="text"></th>
      <th data-filter="select"></th>
      <th data-filter="text"></th>
      <th data-filter="select"></th>
      <th data-filter="text"></th>
      <th data-filter="text"></th>
      <th data-filter="select"></th>
    </tr>
  </thead>
  <tbody>
  {% for post in site.posts %}
    {% assign c = post.catalog %}
    <tr>
      <td class="al-num">{{ forloop.rindex }}</td>
      <td class="al-date">{{ post.date | date: "%Y-%m-%d" }}</td>
      <td>{{ c.type | escape }}</td>
      <td>{{ c.authors | escape }}</td>
      <td class="al-num">{{ c.year }}</td>
      <td><a href="{{ post.url | relative_url }}">{{ c.title | default: post.title | escape }}</a></td>
      <td>{{ c.source | escape }}</td>
      <td>{{ c.tag | escape }}</td>
    </tr>
  {% endfor %}
  </tbody>
</table>
</div>

{% raw %}
<script>
(function () {
  function init() {
    var table = document.getElementById('al-table');
    if (!table) return;
    var tbody = table.tBodies[0];
    var rows = Array.prototype.slice.call(tbody.rows);
    var heads = table.querySelectorAll('thead tr.al-heads th');
    var filterCells = table.querySelectorAll('thead tr.al-filters th');
    var searchBox = document.getElementById('al-search');
    var countEl = document.getElementById('al-count');
    var colFilters = []; // {type, el}
    var sortCol = 1, sortDir = -1; // 初期: 投稿日の新しい順

    function cellText(row, i) { return row.cells[i].textContent.trim(); }
    function norm(s) { return s.toLowerCase().replace(/\s+/g, ' '); }

    // 各行の検索用テキストを事前に作る
    rows.forEach(function (r) {
      r._text = norm(Array.prototype.map.call(r.cells, function (c) { return c.textContent; }).join(' '));
    });

    // 列フィルタを作る
    Array.prototype.forEach.call(filterCells, function (cell, i) {
      var mode = cell.getAttribute('data-filter');
      if (mode === 'select') {
        var sel = document.createElement('select');
        var all = document.createElement('option');
        all.value = ''; all.textContent = '（すべて）';
        sel.appendChild(all);
        var seen = {};
        rows.forEach(function (r) { var v = cellText(r, i); if (v) seen[v] = true; });
        var vals = Object.keys(seen).sort(function (a, b) {
          return (/^\d+$/.test(a) && /^\d+$/.test(b)) ? b - a : a.localeCompare(b, 'ja');
        });
        vals.forEach(function (v) {
          var o = document.createElement('option'); o.value = v; o.textContent = v; sel.appendChild(o);
        });
        sel.addEventListener('change', apply);
        cell.appendChild(sel);
        colFilters[i] = { type: 'select', el: sel };
      } else if (mode === 'text') {
        var inp = document.createElement('input');
        inp.type = 'text'; inp.placeholder = '絞り込み';
        inp.addEventListener('input', apply);
        cell.appendChild(inp);
        colFilters[i] = { type: 'text', el: inp };
      }
    });

    function apply() {
      var words = norm(searchBox.value.trim()).split(' ').filter(Boolean);
      var shown = 0;
      rows.forEach(function (r) {
        var ok = words.every(function (w) { return r._text.indexOf(w) !== -1; });
        for (var i = 0; ok && i < colFilters.length; i++) {
          var f = colFilters[i];
          if (!f) continue;
          var v = f.el.value;
          if (!v) continue;
          var t = cellText(r, i);
          ok = (f.type === 'select') ? (t === v) : (norm(t).indexOf(norm(v)) !== -1);
        }
        r.style.display = ok ? '' : 'none';
        if (ok) shown++;
      });
      countEl.textContent = shown + ' 件 / 全 ' + rows.length + ' 件';
    }

    function sortRows() {
      var type = heads[sortCol].getAttribute('data-type');
      rows.sort(function (a, b) {
        var x = cellText(a, sortCol), y = cellText(b, sortCol), r;
        if (type === 'num') {
          var nx = parseFloat(x), ny = parseFloat(y);
          if (isNaN(nx) && isNaN(ny)) r = 0;
          else if (isNaN(nx)) return 1;      // 空欄は常に末尾
          else if (isNaN(ny)) return -1;
          else r = nx - ny;
        } else {
          if (x === '' && y !== '') return 1;
          if (y === '' && x !== '') return -1;
          r = x.localeCompare(y, 'ja');
        }
        return r * sortDir;
      });
      rows.forEach(function (r) { tbody.appendChild(r); });
      Array.prototype.forEach.call(heads, function (h, i) {
        var a = h.querySelector('.al-arrow');
        if (!a) { a = document.createElement('span'); a.className = 'al-arrow'; h.appendChild(a); }
        a.textContent = (i === sortCol) ? (sortDir === 1 ? '▲' : '▼') : '';
      });
    }

    Array.prototype.forEach.call(heads, function (h, i) {
      h.addEventListener('click', function () {
        if (sortCol === i) { sortDir = -sortDir; } else { sortCol = i; sortDir = 1; }
        sortRows();
      });
    });

    searchBox.addEventListener('input', apply);
    document.getElementById('al-reset').addEventListener('click', function () {
      searchBox.value = '';
      colFilters.forEach(function (f) { if (f) f.el.value = ''; });
      apply();
    });

    sortRows();
    apply();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
</script>
{% endraw %}
