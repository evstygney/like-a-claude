#!/usr/bin/env python3
"""Проверяет длину текста в UTF-8 по включительным границам."""

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="путь к текстовому файлу")
    parser.add_argument("--min", type=int, dest="minimum", help="минимум знаков")
    parser.add_argument("--max", type=int, dest="maximum", help="максимум знаков")
    parser.add_argument("--strip-outer", action="store_true", help="исключить пробельные символы по краям")
    args = parser.parse_args()

    if args.minimum is None and args.maximum is None:
        parser.error("укажи хотя бы одну границу: --min или --max")
    if any(bound is not None and bound < 0 for bound in (args.minimum, args.maximum)):
        parser.error("границы должны быть неотрицательными")
    if args.minimum is not None and args.maximum is not None and args.minimum > args.maximum:
        parser.error("--min должен быть меньше или равен --max")

    try:
        content = args.file.read_bytes().decode("utf-8-sig")
    except (OSError, UnicodeError) as error:
        parser.error(f"не удалось прочитать UTF-8: {error}")

    content = content.replace("\r\n", "\n")
    if args.strip_outer:
        content = content.strip()

    count = len(content)
    under_minimum = max(args.minimum - count, 0) if args.minimum is not None else 0
    over_maximum = max(count - args.maximum, 0) if args.maximum is not None else 0
    passed = under_minimum == 0 and over_maximum == 0
    print(json.dumps({
        "file": str(args.file),
        "characters": count,
        "minimum": args.minimum,
        "maximum": args.maximum,
        "under_minimum": under_minimum,
        "over_maximum": over_maximum,
        "passed": passed,
    }))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
