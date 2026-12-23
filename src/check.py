"""Compare one basket against an authorized, normalized store snapshot."""

import argparse
import csv
import json
import re
import sys
from datetime import date
from pathlib import Path


def rows(path, headers):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != headers.split(","):
            raise ValueError(f"expected columns: {headers}")
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"wrong width at line {reader.line_num}")
            yield row


def code(value):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,39}", value):
        raise ValueError("invalid store or item code")
    return value


def amount(value, minimum=0):
    if not re.fullmatch(r"[0-9]{1,9}", value) or int(value) < minimum:
        raise ValueError("invalid quantity")
    return int(value)


def compare(basket, stock):
    needs = {}
    for row in rows(basket, "item,need"):
        item = code(row["item"])
        if item in needs:
            raise ValueError("duplicate basket item")
        needs[item] = amount(row["need"], 1)
    stores = {}
    snapshot = None
    for row in rows(stock, "snapshot,store,item,units"):
        stamp = date.fromisoformat(row["snapshot"]).isoformat()
        if stamp != row["snapshot"] or snapshot not in (None, stamp):
            raise ValueError("expected one YYYY-MM-DD snapshot")
        snapshot = stamp
        store = stores.setdefault(code(row["store"]), {})
        item = code(row["item"])
        if item in store:
            raise ValueError("duplicate store/item")
        store[item] = None if row["units"] == "" else amount(row["units"])
    if not needs or not stores:
        raise ValueError("both inputs require data")
    result = []
    for name, store in sorted(stores.items()):
        missing, empty, short = [], [], []
        for item, need in sorted(needs.items()):
            have = store.get(item)
            if have is None:
                missing.append(item)
            elif have == 0:
                empty.append(item)
            elif have < need:
                short.append(item)
        status = "short" if empty or short else "unknown" if missing else "ready"
        result.append(
            {
                "snapshot": snapshot,
                "store": name,
                "status": status,
                "out_of_stock": empty,
                "insufficient": short,
                "unknown": missing,
            }
        )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("basket")
    parser.add_argument("stock")
    parser.add_argument("--format", choices=["csv", "json"], default="csv")
    args = parser.parse_args()
    try:
        result = compare(args.basket, args.stock)
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(result[0])
        for row in result:
            writer.writerow(
                ["|".join(v) if isinstance(v, list) else v for v in row.values()]
            )


if __name__ == "__main__":
    main()
