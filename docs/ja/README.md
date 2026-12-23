<h1 align="center">Python で Walmart の買い物リストを店舗別に照合する</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

マグカップを二つとお茶を一箱、同じ店で買えるでしょうか。全店の合計では分かりません。店舗ごとに必要数を比べ、欠品と未報告を区別します。

架空のデータを使います。Walmart の公式形式やリアルタイム検索ではありません。[CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=walmart-store-stock-check&utm_content=repository-readme) は別途許可された認証テストの参考です。

## クイックスタート

ルートで Python 3.12 を使用します。追加パッケージは不要です。

```sh
python3 src/check.py examples/basket.csv examples/stock.csv
python3 src/check.py examples/basket.csv examples/stock.csv --format json > stock-report.json
```

## 結果の読み方

[basket.csv](../../examples/basket.csv) + [stock.csv](../../examples/stock.csv) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

```csv
snapshot,store,status,out_of_stock,insufficient,unknown
2026-12-23,S01,ready,,,
2026-12-23,S02,short,MUG,,
2026-12-23,S03,unknown,,,TEA
2026-12-23,S04,short,,MUG,TEA
```

S01 は全品が揃い、S02 はカップがゼロです。S03 はお茶の行がなく不明。S04 はカップが一つで、お茶は空欄です。不足が確定しても、お茶は不明のままです。

## 仕組み

許可されたデータを見本の列名に合わせ、日付、受取方法、単位を統一します。必要数は正の整数、在庫は非負整数か空欄です。ID は半角英数字で始め、英数字と `_` と `-` で40文字以内にします。

[src/check.py](../../src/check.py)

店舗ごとに対象品だけを調べ、確定した不足を優先します。記録のない店舗は対象外。複数の品番は CSV では `|` 区切り、JSON では配列です。重複、日付の混在、数量の誤りは元データで直します。

## テスト

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[検証項目](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

個人情報を含まない許可済みファイルだけを使い、実データは別に保管します。認証が必要なら停止します。予約はできません。

## Conclusion

S03 は欠品と決めずに担当者に確認します。処理はオフラインで、[CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=walmart-store-stock-check&utm_content=repository-readme) に在庫を送信しません。

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by Walmart.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
