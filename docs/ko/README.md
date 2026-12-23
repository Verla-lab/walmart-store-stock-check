<h1 align="center">Python으로 Walmart 매장별 장보기 목록 재고 확인하기</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

머그잔 두 개와 차 한 상자를 같은 매장에서 살 수 있을까요? 전체 재고 합계만으로는 알 수 없습니다. 매장별로 수량을 대조하고 품절과 정보 누락을 구분합니다.

가상 데이터이며 공식 파일 형식이나 실시간 조회가 아닙니다. [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=walmart-store-stock-check&utm_content=repository-readme) 제품은 별도로 허가된 인증 테스트의 참고 자료입니다.

## 빠른 시작

프로젝트 루트에서 Python 3.12로 실행합니다. 추가 패키지는 필요 없습니다.

```sh
python3 src/check.py examples/basket.csv examples/stock.csv
python3 src/check.py examples/basket.csv examples/stock.csv --format json > stock-report.json
```

## 결과 읽기

[basket.csv](../../examples/basket.csv) + [stock.csv](../../examples/stock.csv) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

```csv
snapshot,store,status,out_of_stock,insufficient,unknown
2026-12-23,S01,ready,,,
2026-12-23,S02,short,MUG,,
2026-12-23,S03,unknown,,,TEA
2026-12-23,S04,short,,MUG,TEA
```

S01은 모두 충분하고 S02는 머그잔이 없습니다. S03에는 차 항목이 없습니다. S04에는 머그잔이 하나뿐이고 차 수량은 비어 있어 부족과 미확인이 함께 표시됩니다.

## 동작 방식

허가된 자료를 예제 열에 맞추고 날짜, 수령 방식과 단위를 통일하세요. 필요 수량은 양의 정수, 재고는 0 이상의 정수 또는 빈칸입니다. 코드는 영문이나 숫자로 시작하고 이후 `_`, `-`도 허용하며 최대 40자입니다.

[src/check.py](../../src/check.py)

매장별로 목록의 상품만 비교합니다. 확인된 부족이 우선이고 기록이 전혀 없는 매장은 제외됩니다. CSV는 `|`로 구분하며 JSON은 배열을 씁니다. 중복, 날짜 혼합, 수량 오류는 원본에서 수정하세요.

## 테스트

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[검토 항목](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

개인정보가 없는 허가된 재고 자료만 사용하세요. 실데이터는 저장소 밖에 보관하고 인증 요청이 나오면 중단하세요. 재고를 예약하지 않습니다.

## Conclusion

S03의 차 재고를 확인한 뒤 품절 여부를 판단하세요. 로컬에서 처리하며 [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=walmart-store-stock-check&utm_content=repository-readme) 서비스로 데이터를 보내지 않습니다.

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by Walmart.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
