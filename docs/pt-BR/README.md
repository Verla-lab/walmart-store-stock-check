<h1 align="center">Como conferir qual loja Walmart tem todos os itens da lista com Python</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

Dá para comprar duas canecas e uma caixa de chá na mesma loja? Somar o estoque da rede não responde à pergunta. Compare cada loja sem confundir falta de informação com estoque zerado.

Os arquivos são fictícios. Não há consulta ao vivo nem formato oficial. [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=walmart-store-stock-check&utm_content=repository-readme) aparece apenas como referência para testes de verificação autorizados à parte.

## Início rápido

Na raiz do projeto, use Python 3.12, sem pacotes adicionais.

```sh
python3 src/check.py examples/basket.csv examples/stock.csv
python3 src/check.py examples/basket.csv examples/stock.csv --format json > stock-report.json
```

## Como ler o resultado

[basket.csv](../../examples/basket.csv) + [stock.csv](../../examples/stock.csv) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

```csv
snapshot,store,status,out_of_stock,insufficient,unknown
2026-12-23,S01,ready,,,
2026-12-23,S02,short,MUG,,
2026-12-23,S03,unknown,,,TEA
2026-12-23,S04,short,,MUG,TEA
```

S01 atende à lista. S02 não tem canecas. Em S03 falta a linha do chá. S04 tem uma caneca e o campo do chá em branco: há uma falta confirmada e uma quantidade desconhecida.

## Como funciona

Adapte os dados autorizados às colunas do exemplo. Use uma data, um canal e unidades compatíveis. A demanda exige inteiros positivos; o estoque aceita inteiros não negativos ou campos vazios. Códigos ASCII alfanuméricos de até 40 caracteres aceitam `_` e `-` após o primeiro.

[src/check.py](../../src/check.py)

O cálculo agrupa por loja e prioriza faltas confirmadas. Lojas ausentes ficam de fora. O CSV separa códigos com `|` e o JSON usa listas. Corrija duplicações, datas diferentes ou quantidades inválidas na origem.

## Testes

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Lista de revisão](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

Use estoques autorizados sem informações pessoais. Mantenha dados reais fora do projeto. Pare se houver verificação. O relatório não faz reservas.

## Conclusion

Confirme o chá da S03 antes de declarar falta. O processamento é local e não envia dados ao [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=walmart-store-stock-check&utm_content=repository-readme).

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by Walmart.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
