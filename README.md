<h1 align="center">How to Check Walmart Store Stock for an Entire Shopping List with Python</h1>

[English](README.md) · [简体中文](docs/zh-CN/README.md) · [日本語](docs/ja/README.md) · [Español](docs/es/README.md) · [Português](docs/pt-BR/README.md) · [한국어](docs/ko/README.md)

## Introduction

Can one store supply two mugs and a box of tea? A stock total across four stores cannot answer that. This Python example checks every line against the same store and keeps missing records separate from confirmed shortages.

Use the fictional files first. This is not a live Walmart lookup or an official export schema. [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=walmart-store-stock-check&utm_content=repository-readme) is mentioned only for separate, authorized verification QA.

## Quick Start

Run from the project root with Python 3.12. No packages required.

```sh
python3 src/check.py examples/basket.csv examples/stock.csv
python3 src/check.py examples/basket.csv examples/stock.csv --format json > stock-report.json
```

## Read the result

[basket.csv](examples/basket.csv) + [stock.csv](examples/stock.csv) → [CSV](examples/report.csv) · [JSON](examples/report.json)

```csv
snapshot,store,status,out_of_stock,insufficient,unknown
2026-12-23,S01,ready,,,
2026-12-23,S02,short,MUG,,
2026-12-23,S03,unknown,,,TEA
2026-12-23,S04,short,,MUG,TEA
```

S01 has exactly two mugs and enough tea. S02 has zero mugs. S03 is missing the tea row, so its result is unknown. S04 has one mug and a blank tea count: the mug shortage is already certain, but tea stays unknown.

## How it works

Map an authorized export to the sample headers. Use one date, one fulfillment channel and consistent units. Each item needs a positive integer; stock accepts nonnegative integers or an empty cell. Store and item codes must start with an ASCII letter or digit, followed by up to 39 letters, digits, underscores or hyphens. Keep identifiers as text when importing CSV.

[src/check.py](src/check.py)

The script groups by store, then checks requested items only. A confirmed shortage wins over uncertainty. Only stores appearing in the file are included. CSV joins item codes with `|`; JSON uses arrays. Duplicate keys, mixed dates or invalid counts? Correct the export instead of filling gaps with zeros.

## Testing

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Engineering checklist](REVIEW.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

## Responsible Use

Work only with permitted, non-personal inventory. Keep real files outside the repository. Stop at any access check. A snapshot cannot guarantee a pickup or reserve a product.

## Conclusion

Check S03 with the data owner before labeling it out of stock. The report runs entirely offline and never sends inventory to [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=walmart-store-stock-check&utm_content=repository-readme).

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by Walmart.

Developer sharing CapSolver integration examples.

## License

[MIT](LICENSE)
