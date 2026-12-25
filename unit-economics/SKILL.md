---
name: unit-economics
description: Calculates acquisition cost, gross margin, payback and lifetime value for each customer type and gives a verdict of grow, fix or stop, with the formulas and the least reliable input shown. Use when the user asks about unit economics, CAC, LTV, payback period, churn impact, or whether customers are profitable.
---

# Unit Economics Check

Growth multiplies what is already true. If each customer adds money, growth helps. If each one costs money, growth brings the wall closer. So look at one customer before a thousand, and at one type of customer at a time, because averages hide the answer.

## 1. Collect, per customer type

| Input | Watch for |
|---|---|
| Sales and marketing cost in a period | Include salaries and the founder's hours, not only ads |
| Customers won in the same period | If sales take three months, use costs from three months earlier |
| Monthly price | What they pay after discounts |
| Monthly cost to serve | Hosting, AI usage, support, payment fees, people who deliver |
| Monthly churn | Customers lost in a month ÷ customers at its start |

Split by type before calculating: size, plan, channel or industry. If the user only has totals, calculate them, call the result an average, and say which split to try first.

For one-time sales, use the margin of the first purchase and the number of repeat purchases in a year instead of churn, and calculate by hand.

## 2. Calculate

```bash
python3 scripts/unit_economics.py types.json
```

The same example is in [assets/example-types.json](assets/example-types.json), ready to copy:

```json
[
  {"name": "Small clinics", "sales_marketing_cost": 12000, "customers_won": 20,
   "monthly_price": 150, "monthly_cost_to_serve": 45, "monthly_churn_percent": 4}
]
```

The formulas, to show the user:

- Acquisition cost = sales and marketing cost ÷ customers won
- Monthly margin = price − cost to serve
- Payback in months = acquisition cost ÷ monthly margin
- Lifetime in months = 1 ÷ monthly churn, limited to 36
- Lifetime value = monthly margin × lifetime

The limit exists because a young company can't know that customers stay for ten years. Change it with `--max-months`.

## 3. Give a verdict

| Verdict | Rule |
|---|---|
| **GROW** | Lifetime value is at least 3 times acquisition cost, and payback is 12 months or less |
| **FIX** | It makes money on each customer, and misses one of those |
| **STOP** | The margin is zero or negative, or lifetime value is below acquisition cost |

Three times and twelve months are common rules of thumb for subscriptions, not laws. Change them with `--min-ratio` and `--max-payback` when the business has a reason. A company with little cash needs a shorter payback than one that has just raised.

STOP means stop spending to win more of them until something changes. It doesn't mean dropping the customers you have.

## 4. Explain it

- One line per type: verdict and the reason
- For each FIX, which single lever gets it to GROW, with the number it has to reach: price, cost to serve, churn or acquisition cost. Run the script again with that number to prove it.
- **The least reliable input,** and how to get a better one. With fewer than ten customers it is nearly always churn.
- Where to put the next quarter

## Rules

- Never fill in a missing number silently. Use a marked guess and show the result at half and at double.
- Small numbers give a direction. Say so when a type has fewer than ten customers.
- Show the calculation, so that the user can explain it to someone else.
