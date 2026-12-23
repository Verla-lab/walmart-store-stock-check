<h1 align="center">用 Python 检查 Walmart 哪家门店能备齐购物清单</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

想在同一家店买两个杯子和一盒茶，四家店的库存加起来够用，并不代表其中一家能备齐。这个脚本逐店核对每一项，还能分清「明确缺货」和「没报库存」。

先用虚构样本跑一遍。这里没有实时查询，也不是 Walmart 官方导出格式。[CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=walmart-store-stock-check&utm_content=repository-readme) 仅作为独立的授权验证测试背景。

## 快速开始

在项目根目录用 Python 3.12 运行，无需安装依赖。

```sh
python3 src/check.py examples/basket.csv examples/stock.csv
python3 src/check.py examples/basket.csv examples/stock.csv --format json > stock-report.json
```

## 怎么看结果

[basket.csv](../../examples/basket.csv) + [stock.csv](../../examples/stock.csv) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

```csv
snapshot,store,status,out_of_stock,insufficient,unknown
2026-12-23,S01,ready,,,
2026-12-23,S02,short,MUG,,
2026-12-23,S03,unknown,,,TEA
2026-12-23,S04,short,,MUG,TEA
```

S01 的杯子刚好够，茶也够。S02 的杯子为零。S03 没有茶这一行，不能判缺货。S04 只剩一个杯子，茶的数量留空：已能确定配不齐，但茶的库存仍是未知。

## 实现与输入

将授权导出映射为样本表头，统一日期、履约渠道和计量单位。需求量是正整数，库存可填非负整数或留空。门店和商品编号以英文字母或数字开头，可含下划线和短横线，最多 40 位。用表格软件打开时将编号设为文本。

[src/check.py](../../src/check.py)

脚本按门店分组，只检查清单内商品。明确的短缺优先于未知。完全没有出现在快照里的门店不参与统计。CSV 用 `|` 分隔多个编号，JSON 保留数组。若出现重复键、混合日期或无效数量，请修正源文件，不要用零补空。

## 验证方法

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[研发验收清单](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

只处理获准使用且不含个人信息的库存。真实文件放在仓库外，遇到验证就停止。快照不代表可下单或已锁定库存。

## Conclusion

应先向数据负责人核对 S03 的茶叶库存，再判断是否缺货。报告全程离线，不向 [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=walmart-store-stock-check&utm_content=repository-readme) 发送数据。

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by Walmart.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
