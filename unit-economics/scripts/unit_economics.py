#!/usr/bin/env python3
"""Unit economics per customer type, from a JSON list.

Usage: python3 unit_economics.py types.json [--max-months 36] [--min-ratio 3] [--max-payback 12]
The input format is described in SKILL.md. Needs Python 3.8 or newer.
"""
import argparse
import json
import math
import sys

FIELDS = ("sales_marketing_cost", "customers_won", "monthly_price",
          "monthly_cost_to_serve", "monthly_churn_percent")
SMALL_SAMPLE = 10


class InputError(Exception):
    pass


def load(path):
    try:
        with open(path, encoding="utf-8-sig") as handle:
            rows = json.load(handle)
    except (OSError, ValueError) as error:
        raise InputError(f"Cannot read {path}: {error}") from None
    if not isinstance(rows, list) or not rows:
        raise InputError("The file must be a list with at least one customer type")
    for index, row in enumerate(rows, 1):
        if not isinstance(row, dict) or not row.get("name"):
            raise InputError(f"Type {index} needs a name")
        for field in FIELDS:
            value = row.get(field)
            if isinstance(value, bool) or not isinstance(value, (int, float)) \
                    or not math.isfinite(value) or value < 0:
                raise InputError(f"{field} of '{row['name']}' must be a number, 0 or more, got {value!r}")
        if row["monthly_churn_percent"] > 100:
            raise InputError(f"monthly_churn_percent of '{row['name']}' is above 100")
    return rows


def calculate(row, max_months, min_ratio, max_payback):
    margin = row["monthly_price"] - row["monthly_cost_to_serve"]
    churn = row["monthly_churn_percent"] / 100
    months = min(1 / churn, max_months) if churn else max_months
    value = margin * months
    cost = row["sales_marketing_cost"] / row["customers_won"] if row["customers_won"] else None
    payback = cost / margin if cost is not None and margin > 0 else None
    if margin <= 0:
        verdict = "STOP"
    elif cost is None:
        verdict = "NO DATA"
    elif value < cost:
        verdict = "STOP"
    elif value >= min_ratio * cost and payback <= max_payback:
        verdict = "GROW"
    else:
        verdict = "FIX"
    notes = []
    if row["customers_won"] < SMALL_SAMPLE:
        notes.append(f"only {row['customers_won']:g} customers won: a direction, not a conclusion")
    if not churn or 1 / churn > max_months:
        notes.append(f"lifetime limited to {max_months:g} months")
    if margin <= 0:
        notes.append("each customer costs at least what they pay")
    return margin, months, value, cost, payback, verdict, notes


def main():
    parser = argparse.ArgumentParser(description="Unit economics per customer type")
    parser.add_argument("file")
    parser.add_argument("--max-months", type=float, default=36)
    parser.add_argument("--min-ratio", type=float, default=3)
    parser.add_argument("--max-payback", type=float, default=12)
    args = parser.parse_args()
    if min(args.max_months, args.min_ratio, args.max_payback) <= 0:
        parser.error("all limits must be above 0")
    try:
        rows = load(args.file)
    except InputError as error:
        sys.exit(f"Error: {error}")
    print("| Type | Acquisition cost | Monthly margin | Margin % | Payback (months) | Lifetime (months) | Lifetime value | Value ÷ cost | Verdict |")
    print("|---|---|---|---|---|---|---|---|---|")
    all_notes = []
    for row in rows:
        margin, months, value, cost, payback, verdict, notes = calculate(
            row, args.max_months, args.min_ratio, args.max_payback)
        price = row["monthly_price"]
        cells = [
            row["name"],
            "n/a" if cost is None else f"{cost:,.0f}",
            f"{margin:,.2f}",
            f"{margin / price:.0%}" if price else "n/a",
            "never" if margin <= 0 else "n/a" if payback is None else f"{payback:.1f}",
            f"{months:.1f}",
            f"{value:,.0f}",
            f"{value / cost:.1f}" if cost else "n/a",
            f"**{verdict}**",
        ]
        print("| " + " | ".join(cells) + " |")
        all_notes += [f"- {row['name']}: {note}" for note in notes]
    if all_notes:
        print("\n" + "\n".join(all_notes))


if __name__ == "__main__":
    main()
