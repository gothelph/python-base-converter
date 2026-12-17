"""Перевести целое число в другую систему счисления."""

import argparse

DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def parse_base(value: str) -> int:
    try:
        base = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Основание должно быть целым числом.") from exc
    if not 2 <= base <= len(DIGITS):
        raise argparse.ArgumentTypeError("Основание должно быть от 2 до 36.")
    return base


def to_base(number: int, base: int) -> str:
    if number == 0:
        return "0"
    sign = "-" if number < 0 else ""
    number = abs(number)
    digits = []
    while number:
        number, digit = divmod(number, base)
        digits.append(DIGITS[digit])
    return sign + "".join(reversed(digits))


def main() -> None:
    parser = argparse.ArgumentParser(description="Конвертер систем счисления")
    parser.add_argument("number", metavar="ЧИСЛО")
    parser.add_argument("--from-base", type=parse_base, required=True)
    parser.add_argument("--to-base", type=parse_base, required=True)
    args = parser.parse_args()
    try:
        number = int(args.number, args.from_base)
    except ValueError:
        parser.error(f"Не удалось прочитать число в системе с основанием {args.from_base}.")
    print(to_base(number, args.to_base))


if __name__ == "__main__":
    main()
