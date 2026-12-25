#!/usr/bin/env python3
"""13-week cash forecast in three versions, from a JSON file.

Usage: python3 runway.py cash.json [--sales-drop 30] [--days-late 45]
The input format is described in SKILL.md. Needs Python 3.8 or newer.
"""
import argparse
import calendar
import json
import math
import sys
from collections import defaultdict
from datetime import date, timedelta

WEEKS = 13
DEFAULT_REACTION_WEEKS = 4


class InputError(Exception):
    pass


def number(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise InputError(f"{label} must be a number, got {value!r}")
    return value


def day(value, label):
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        raise InputError(f"{label} must be a date like 2027-01-31, got {value!r}") from None


def next_month(first, months):
    """The same day `months` later, or the last day of a shorter month."""
    index = first.month - 1 + months
    year, month = first.year + index // 12, index % 12 + 1
    return date(year, month, min(first.day, calendar.monthrange(year, month)[1]))


def occurrences(item, start, end):
    """Dates on which a payment happens before `end`."""
    label = item["name"]
    first = day(item.get("date"), f"date of '{label}'")
    if first < start:
        raise InputError(f"'{label}' is dated before the start. Use the date you now expect it.")
    every = item.get("every")
    if every not in (None, "week", "month"):
        raise InputError(f"every of '{label}' must be week or month, got {every!r}")
    last = day(item["until"], f"until of '{label}'") if item.get("until") else end
    count, current = 0, first
    while current < end and current <= last:
        yield current
        if every is None:
            return
        count += 1
        current = first + timedelta(weeks=count) if every == "week" else next_month(first, count)


def load(path):
    try:
        with open(path, encoding="utf-8-sig") as handle:
            data = json.load(handle)
    except (OSError, ValueError) as error:
        raise InputError(f"Cannot read {path}: {error}") from None
    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        raise InputError("The file must be an object with a list called items")
    start = day(data.get("start"), "start")
    end = start + timedelta(weeks=WEEKS)
    cash = number(data.get("cash"), "cash")
    safety = number(data.get("safety_level", 0), "safety_level")
    reaction = number(data.get("reaction_weeks", DEFAULT_REACTION_WEEKS), "reaction_weeks")
    if reaction < 0 or reaction != int(reaction):
        raise InputError("reaction_weeks must be a whole number, 0 or more")
    moves = []
    for index, item in enumerate(data["items"], 1):
        if not isinstance(item, dict) or not item.get("name"):
            raise InputError(f"Item {index} needs a name")
        if item.get("type") not in ("in", "out"):
            raise InputError(f"type of '{item['name']}' must be in or out")
        amount = number(item.get("amount"), f"amount of '{item['name']}'")
        if amount < 0:
            raise InputError(f"amount of '{item['name']}' must be positive; type says the direction")
        for when in occurrences(item, start, end):
            moves.append({
                "date": when,
                "amount": amount,
                "in": item["type"] == "in",
                "signed": bool(item.get("signed")),
                "customer": item.get("customer"),
            })
    return start, end, cash, safety, int(reaction), moves


def forecast(start, end, cash, moves):
    """Per week: money in, money out, closing balance, lowest balance in the week."""
    by_day = defaultdict(lambda: [0, 0])
    for move in moves:
        if move["date"] < end:
            by_day[move["date"]][0 if move["in"] else 1] += move["amount"]
    weeks = []
    for week in range(WEEKS):
        total_in = total_out = 0
        lowest = cash
        for offset in range(7):
            money_in, money_out = by_day.get(start + timedelta(weeks=week, days=offset), (0, 0))
            # Payments leave before income lands, which is the careful order.
            lowest = min(lowest, cash - money_out)
            cash += money_in - money_out
            total_in += money_in
            total_out += money_out
        weeks.append((total_in, total_out, cash, lowest))
    return weeks


def report(title, start, weeks, safety, reaction):
    print(f"\n## {title}\n")
    print("| Week | Starts | In | Out | End balance | Lowest in week |")
    print("|---|---|---|---|---|---|")
    for index, (money_in, money_out, balance, lowest) in enumerate(weeks, 1):
        starts = start + timedelta(weeks=index - 1)
        print(f"| {index} | {starts} | {money_in:,.0f} | {money_out:,.0f} | {balance:,.0f} | {lowest:,.0f} |")
    low = min(range(WEEKS), key=lambda i: weeks[i][3])
    print(f"\n- Lowest balance: {weeks[low][3]:,.0f} in week {low + 1}")
    breach = next((i for i, week in enumerate(weeks, 1) if week[3] < safety), None)
    if breach is None:
        print(f"- Stays at or above the safety level ({safety:,.0f}) for all {WEEKS} weeks")
    else:
        print(f"- Below the safety level ({safety:,.0f}) in week {breach}, starting {start + timedelta(weeks=breach - 1)}")
        act = breach - reaction
        if act >= 1:
            print(f"- Last week to act: week {act}, starting {start + timedelta(weeks=act - 1)} ({reaction} weeks before)")
        else:
            print(f"- Last week to act: already passed. An action that takes {reaction} weeks comes too late, so look for faster ones today")
    empty = next((i for i, week in enumerate(weeks, 1) if week[3] < 0), None)
    if empty:
        print(f"- Cash runs out in week {empty}")


def main():
    parser = argparse.ArgumentParser(description="13-week cash forecast in three versions")
    parser.add_argument("file")
    parser.add_argument("--sales-drop", type=float, default=30, help="percent, default 30")
    parser.add_argument("--days-late", type=int, default=45, help="default 45")
    args = parser.parse_args()
    if not 0 <= args.sales_drop <= 100 or args.days_late < 0:
        parser.error("--sales-drop must be 0 to 100 and --days-late 0 or more")
    try:
        start, end, cash, safety, reaction, moves = load(args.file)
    except InputError as error:
        sys.exit(f"Error: {error}")

    report("Expected", start, forecast(start, end, cash, moves), safety, reaction)

    factor = 1 - args.sales_drop / 100
    lower = [dict(m, amount=m["amount"] * factor) if m["in"] and not m["signed"] else m for m in moves]
    report(f"Sales {args.sales_drop:g}% lower", start, forecast(start, end, cash, lower), safety, reaction)
    if not any(m["in"] and not m["signed"] for m in moves):
        print("- All income is marked signed, so this version equals the expected one")

    income = defaultdict(float)
    for move in moves:
        if move["in"] and move["customer"]:
            income[move["customer"]] += move["amount"]
    if not income:
        print("\n## Largest customer late\n\nSkipped: no income has a customer. Add customer to the income items.")
        return
    largest = max(income, key=income.get)
    late = [dict(m, date=m["date"] + timedelta(days=args.days_late))
            if m["in"] and m["customer"] == largest else m for m in moves]
    report(f"{largest} pays {args.days_late} days late", start, forecast(start, end, cash, late), safety, reaction)
    pushed = sum(m["amount"] for m in late if m["date"] >= end)
    if pushed:
        print(f"- {pushed:,.0f} from {largest} moves past week {WEEKS}, so it is not in this table")


if __name__ == "__main__":
    main()
