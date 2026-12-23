<h1 align="center">Cómo comprobar qué tienda Walmart tiene toda tu lista con Python</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

¿Puedes comprar dos tazas y una caja de té en la misma tienda? Sumar el inventario de toda la cadena no basta. Compara las cantidades por tienda sin confundir datos ausentes con existencias agotadas.

Los archivos son ficticios. No representan un formato oficial ni una consulta en vivo. [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=walmart-store-stock-check&utm_content=repository-readme) solo se menciona para pruebas de verificación autorizadas por separado.

## Inicio rápido

Ejecuta desde la raíz con Python 3.12, sin paquetes adicionales.

```sh
python3 src/check.py examples/basket.csv examples/stock.csv
python3 src/check.py examples/basket.csv examples/stock.csv --format json > stock-report.json
```

## Interpretar el informe

[basket.csv](../../examples/basket.csv) + [stock.csv](../../examples/stock.csv) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

```csv
snapshot,store,status,out_of_stock,insufficient,unknown
2026-12-23,S01,ready,,,
2026-12-23,S02,short,MUG,,
2026-12-23,S03,unknown,,,TEA
2026-12-23,S04,short,,MUG,TEA
```

S01 cubre la lista. S02 no tiene tazas. En S03 falta la fila del té. En S04 queda una taza y la cantidad de té está vacía: hay un faltante confirmado y un dato desconocido.

## Cómo funciona

Adapta la exportación autorizada a los encabezados de ejemplo. Usa una fecha, un canal y las mismas unidades. La demanda es un entero positivo y las existencias un entero no negativo o una celda vacía. Usa códigos ASCII alfanuméricos de hasta 40 caracteres; se admiten `_` y `-` después del primero.

[src/check.py](../../src/check.py)

Se agrupa por tienda. Un faltante confirmado tiene prioridad. Las tiendas ausentes no se cuentan. CSV separa códigos con `|` y JSON usa listas. Corrige duplicados, fechas mezcladas o cantidades inválidas en el archivo original.

## Pruebas

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Lista de revisión](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

Usa solo inventarios autorizados sin datos personales. Guarda los archivos reales fuera del repositorio. Detente ante una verificación. El informe no reserva productos.

## Conclusion

Confirma el té de S03 antes de marcarlo como agotado. El cálculo es local y no envía datos a [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=walmart-store-stock-check&utm_content=repository-readme).

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by Walmart.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
