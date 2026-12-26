---
name: runway-map
description: Builds a 13-week cash forecast in three versions (expected, sales drop, largest customer pays late) and finds the week cash gets too low and the last week a decision can still change it. Use when the user asks about runway, burn, cash flow forecast, how long the money lasts, or whether they can afford a hire or an expense.
---

# Runway Map

A bank balance says where you are. A runway map says when to decide. The important date is not the one when money runs out. It is the last week in which an action still has time to work.

## 1. Collect real dates

- Cash in the bank today, in one currency
- **Safety level:** the balance they never want to go below. If they have none, suggest one month of costs and mark it a guess.
- **Money in:** each invoice and expected sale, the date it should arrive, the customer, and whether it is already signed
- **Money out:** salaries, rent, tools, suppliers, taxes, loan payments, with their real dates
- **Reaction time:** how many weeks their most likely action needs before it changes the cash. Cutting a tool takes a month, letting someone go includes a notice period, raising money takes months. The default is 4 weeks.

Accounting exports and bank files are better than memory. Ask about the payments people forget: VAT, income tax advances, social security, yearly subscriptions, severance and bonuses. Include tax in the amounts, because cash includes it.

## 2. Calculate

Write the inputs down in this form first, so that every number can be checked. The same example is in [assets/example-cash.json](assets/example-cash.json).

```json
{
  "start": "2027-01-04",
  "cash": 50000,
  "safety_level": 15000,
  "reaction_weeks": 4,
  "items": [
    {"name": "Acme retainer", "type": "in", "amount": 8000, "date": "2027-01-15", "every": "month", "customer": "Acme", "signed": true},
    {"name": "New projects", "type": "in", "amount": 2000, "date": "2027-01-08", "every": "week"},
    {"name": "Salaries", "type": "out", "amount": 21000, "date": "2027-01-10", "every": "month"},
    {"name": "Yearly insurance", "type": "out", "amount": 6000, "date": "2027-02-20"}
  ]
}
```

`every` can be `week` or `month`; leave it out for a single payment. `until` ends a repeating one. The three versions are:

- **Expected:** as entered
- **Sales drop:** income that isn't `signed` is 30% lower
- **Largest customer late:** every payment from the customer with the most income arrives 45 days later

Change the 30% and the 45 days when the user has a better guess.

Calculate with code if you can run it, because thirteen weeks in three versions is easy to get wrong by hand. If you can't, build the table by hand and show each week's sum. Follow these rules:

1. Week 1 starts on `start`, and there are 13 weeks of 7 days. Place every payment on its date. A monthly payment keeps its day, or takes the last day of a shorter month.
2. On each day, subtract what goes out before you add what comes in. That is the careful order.
3. For each week, record money in, money out, the closing balance and the **lowest balance** reached on any day, counting the balance the week opened with.
4. The first week whose lowest balance is under the safety level is the breach week. The last week to act is the breach week minus the reaction weeks. If that is below 1, it has already passed.
5. In the late version, move the dates of that customer's payments. What lands after week 13 drops out of the table, so say how much it is.

An overdue invoice needs the date you now expect it, not its original date.

Check your method on the example before you trust it on real numbers:

| Version | Lowest balance | Week | Below 15,000 | Last week to act | Balance after week 13 |
|---|---|---|---|---|---|
| Expected | 15,000 | 10 | Never | None | 31,000 |
| Sales 30% lower | 9,600 | 10 | Week 10 | Week 6 | 23,200 |
| Acme 45 days late | 7,000 | 10 | Week 10 | Week 6 | 23,000 |

## 3. Explain it

For each version give: the lowest balance and its week, the week cash goes below the safety level, and the **last week to act**. Then:

- Three actions, in order of how much cash they move and how fast. For each: amount, when it is felt, who does it.
- What to do first if the late-customer version is the worst one. It usually is: invoice earlier, ask for a deposit, call them now.
- The assumption that changes the answer most.

If the last week to act has already passed, open with that. Say it calmly and go straight to what can be done today.

To test a decision such as a hire, add it as an item, calculate again and compare the dates.

## 4. Keep it alive

Suggest updating it every Monday: replace the forecast with what happened, add a week at the end, and put the last week to act in the calendar with a name beside it.

## Rules

- List every assumption. Expected sales with no signed deal are the first one.
- Thirteen weeks only. Don't stretch it into a yearly forecast.
- This is a planning tool. Tax, layoffs and debt need an accountant or a lawyer.
