#!/usr/bin/env python3
"""
既存記事のfront matterに `catalog:` ブロックを追記する（初回の一括移行用）。

  python tools/backfill_catalog.py posts_papers_tagged_list.csv            # ドライラン（書き込まない）
  python tools/backfill_catalog.py posts_papers_tagged_list.csv --apply    # 実際に書き込む
  python tools/backfill_catalog.py posts_papers_tagged_list.csv --apply --overwrite  # 既存のcatalogも置き換える

- CSVの「ファイル名」と一致する記事を --posts-dir（既定: _posts）以下から探す
- front matter（先頭の --- ... ---）が無い記事は触らず、報告だけする
- 既に catalog: がある記事は、--overwrite を付けない限りスキップ（再実行しても二重追記されない）
- 改行コード（LF/CRLF）は元のファイルに合わせる
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

COLS = {
    "type": "記事種別",
    "authors": "著者名",
    "year": "発表年度",
    "title": "論文・書籍・記事タイトル",
    "source": "掲載誌・媒体・備考",
    "tag": "タグ（分類）",
}


def yaml_value(key, value):
    value = (value or "").strip()
    if key == "year" and re.fullmatch(r"\d{4}", value):
        return value  # 数値のまま
    return json.dumps(value, ensure_ascii=False)  # JSON文字列はYAMLの二重引用符文字列としても有効


def build_block(row, nl):
    lines = ["catalog:"] + [f"  {k}: {yaml_value(k, row[col])}" for k, col in COLS.items()]
    return nl.join(lines) + nl


def patch(text, row, overwrite):
    """(新しい本文, 状態) を返す。状態: ok / no_front_matter / has_catalog"""
    nl = "\r\n" if "\r\n" in text[:2000] else "\n"
    lines = text.split(nl)
    if not lines or lines[0].strip() != "---":
        return text, "no_front_matter"
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return text, "no_front_matter"

    fm = lines[1:end]
    has = [i for i, l in enumerate(fm) if re.match(r"^catalog\s*:", l)]
    if has:
        if not overwrite:
            return text, "has_catalog"
        i = has[0]
        j = i + 1
        while j < len(fm) and (fm[j].startswith((" ", "\t")) or fm[j].strip() == ""):
            j += 1
        fm = fm[:i] + fm[j:]

    block = build_block(row, nl).rstrip(nl).split(nl)
    new_lines = [lines[0]] + fm + block + lines[end:]
    return nl.join(new_lines), "ok"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--posts-dir", default="_posts")
    ap.add_argument("--apply", action="store_true", help="実際に書き込む（無指定ならドライラン）")
    ap.add_argument("--overwrite", action="store_true", help="既存の catalog: を置き換える")
    args = ap.parse_args()

    posts_dir = Path(args.posts_dir)
    if not posts_dir.is_dir():
        sys.exit(f"{posts_dir} が見つかりません。リポジトリのルートで実行するか --posts-dir を指定してください。")

    index = {}
    for p in posts_dir.rglob("*"):
        if p.is_file() and p.suffix.lower() in (".md", ".markdown", ".html"):
            index.setdefault(p.name, []).append(p)

    with open(args.csv, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    stat = {"ok": [], "no_front_matter": [], "has_catalog": [], "not_found": [], "ambiguous": []}
    for row in rows:
        name = row["ファイル名"].strip()
        paths = index.get(name, [])
        if not paths:
            stat["not_found"].append(name)
            continue
        if len(paths) > 1:
            stat["ambiguous"].append(name)
            continue
        path = paths[0]
        with open(path, newline="", encoding="utf-8") as f:
            text = f.read()
        new_text, state = patch(text, row, args.overwrite)
        stat[state].append(name)
        if state == "ok" and args.apply:
            with open(path, "w", newline="", encoding="utf-8") as f:
                f.write(new_text)

    csv_names = {r["ファイル名"].strip() for r in rows}
    unlisted = sorted(n for n in index if n not in csv_names)

    mode = "書き込み済み" if args.apply else "ドライラン（未書き込み）"
    print(f"== {mode} ==")
    print(f"追記{'した' if args.apply else 'できる'}記事: {len(stat['ok'])}")
    labels = [
        ("has_catalog", "既に catalog あり（スキップ）"),
        ("no_front_matter", "front matter なし（未処理・要確認）"),
        ("ambiguous", "同名ファイルが複数あり（未処理）"),
        ("not_found", "CSVにあるがリポジトリに見つからない"),
    ]
    for key, label in labels:
        if stat[key]:
            print(f"\n{label}: {len(stat[key])}")
            for n in stat[key]:
                print(f"  - {n}")
    if unlisted:
        print(f"\nリポジトリにあるがCSVに無い記事（一覧には空欄で表示されます）: {len(unlisted)}")
        for n in unlisted:
            print(f"  - {n}")
    if not args.apply:
        print("\n問題なければ --apply を付けて再実行してください。")


if __name__ == "__main__":
    main()
