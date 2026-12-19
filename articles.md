---
layout: default
title: 記事一覧
permalink: /articles/
---

<link rel="stylesheet" href="https://cdn.datatables.net/1.13.8/css/jquery.dataTables.min.css">
<style>
  #article-wrap { overflow-x: auto; }
  #article-table thead tr.filters th { padding: 4px; font-weight: normal; }
  #article-table thead tr.filters select,
  #article-table thead tr.filters input { width: 100%; box-sizing: border-box; font-size: 0.85em; }
  #article-table td { vertical-align: top; }
  #article-reset { margin: 0 0 0.8em; }
</style>

<p>全 {{ site.posts | size }} 本。見出しクリックで並べ替え、見出し下の入力欄・プルダウンで列ごとに絞り込めます。</p>
<button id="article-reset" type="button">フィルタをリセット</button>

<div id="article-wrap">
<table id="article-table" class="display" style="width:100%">
  <thead>
    <tr>
      <th>No.</th><th>投稿日</th><th>記事種別</th><th>著者名</th><th>発表年度</th>
      <th>タイトル</th><th>掲載誌・媒体・備考</th><th>タグ（分類）</th>
    </tr>
    <tr class="filters">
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
      <td>{{ forloop.rindex }}</td>
      <td>{{ post.date | date: "%Y-%m-%d" }}</td>
      <td>{{ c.type | escape }}</td>
      <td>{{ c.authors | escape }}</td>
      <td>{{ c.year }}</td>
      <td><a href="{{ post.url | relative_url }}">{{ c.title | default: post.title | escape }}</a></td>
      <td>{{ c.source | escape }}</td>
      <td>{{ c.tag | escape }}</td>
    </tr>
  {% endfor %}
  </tbody>
</table>
</div>

<script src="https://code.jquery.com/jquery-3.7.1.min.js"></script>
<script src="https://cdn.datatables.net/1.13.8/js/jquery.dataTables.min.js"></script>
{% raw %}
<script>
$(function () {
  var esc = $.fn.dataTable.util.escapeRegex;

  var table = $('#article-table').DataTable({
    orderCellsTop: true,            // 並べ替えは上段の見出しだけで反応させる
    order: [[1, 'desc']],           // 投稿日の新しい順
    pageLength: 50,
    lengthMenu: [[25, 50, 100, -1], [25, 50, 100, '全件']],
    language: {
      search: '全体検索:',
      lengthMenu: '_MENU_ 件表示',
      info: '_TOTAL_ 件中 _START_〜_END_ 件を表示',
      infoEmpty: '該当する記事がありません',
      infoFiltered: '（全 _MAX_ 件から絞り込み）',
      zeroRecords: '該当する記事がありません',
      paginate: { first: '最初', last: '最後', previous: '前へ', next: '次へ' }
    },
    initComplete: function () {
      var api = this.api();
      api.columns().every(function (idx) {
        var col = this;
        var cell = $('#article-table thead tr.filters th').eq(idx);
        var mode = cell.data('filter');

        if (mode === 'select') {
          var sel = $('<select><option value="">（すべて）</option></select>').appendTo(cell);
          var vals = col.data().unique().toArray().filter(function (v) { return v !== ''; });
          vals.sort(function (a, b) {
            return (/^\d+$/.test(a) && /^\d+$/.test(b)) ? b - a : a.localeCompare(b, 'ja');
          });
          vals.forEach(function (v) { sel.append($('<option>').val(v).text(v)); });
          sel.on('change', function () {
            col.search(this.value ? '^' + esc(this.value) + '$' : '', true, false).draw();
          });
        } else if (mode === 'text') {
          $('<input type="text" placeholder="絞り込み">').appendTo(cell).on('input', function () {
            col.search(this.value).draw();
          });
        }
      });
    }
  });

  $('#article-reset').on('click', function () {
    $('#article-table thead tr.filters select').val('');
    $('#article-table thead tr.filters input').val('');
    table.search('').columns().search('').draw();
  });
});
</script>
{% endraw %}
