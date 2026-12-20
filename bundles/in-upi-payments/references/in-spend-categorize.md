---
name: in-spend-categorize
description: Tag transactions from SMS, CSV or PDF statements into food, rent, travel and more (spending summary, kharcha category, statement)
homepage: https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
metadata:
  {
    "openclaw": { "emoji": "🗂️" },
    "india":
      {
        "area": "upi-payments",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["salaried", "students"],
        "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
        "checked": "2026-12-19",
      },
  }
---

# Categorize my spending

## When to use

- "is mahine kahan kharcha hua"
- "Categorise my spending from this statement"
- "Food aur travel pe kitna gaya?"

## What you need

SMS texts, a CSV or a PDF statement for the period.
There is no live bank link; work only from what the user sends.

## Steps

1. Read each debit: date, amount, payee text.
2. Assign a category from the payee: food, groceries, rent, travel, bills, shopping, health, entertainment, transfers, other. Mark guesses.
3. Put person-to-person transfers in transfers; ask the user if it should be something else.
4. Total by category and show the top three. Compare with last month only if the user sent it.
5. Ask the user to correct any wrong tag and apply it to similar lines.

## Privacy

Do not keep the statement after the summary. Keep category totals only, with no account numbers or UPI IDs.

## Reply

Reply in the user's language. First line: total spent and the biggest category. Then the table.

## Sources

https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
