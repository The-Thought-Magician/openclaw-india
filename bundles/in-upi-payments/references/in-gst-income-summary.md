---
name: in-gst-income-summary
description: Total the credits in a bank statement by month for freelancers and gig workers, to help with an ITR or GST turnover check (income summary, credits, turnover)
homepage: https://www.rbi.org.in/
metadata:
  {
    "openclaw": {
      "emoji": "🧮"
    },
    "india": {
      "area": "upi-payments",
      "access": "document",
      "languages": [
        "en",
        "hi"
      ],
      "users": [
        "freelancers",
        "gig workers"
      ],
      "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
      "checked": "2026-12-19"
    }
  }
---

# Income summary from a bank statement

## When to use

- "Saal ka income total kitna hai?"
- "Statement se mere credits ka hisab nikaal do"
- "Sum all credits in my bank statement for the financial year"

## What you need

One or more statement PDFs or CSVs covering the period, and the password if locked.
Ask which credits are income; salary, own transfers and loans are not income.

## Steps

1. Open each statement and extract date, narration and credit amount. If a PDF asks for a password, ask the user to type it for this one use.
2. Add up all credits by month. Show a table of month and total.
3. Mark credits that look like not income: transfers from the user's own accounts, loan credits, refunds, and reversals. List them and ask the user which to exclude.
4. Give a total of credits the user confirmed as income for the period.
5. State clearly that this is a sum of what the statement shows, not a tax or GST figure. Whether turnover or income counts for ITR or GST depends on the rules, so tell the user to confirm with a chartered accountant or on the official portal.
6. Check that statements for the period are all included, and say which months are missing.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep statement rows or passwords after the reply. Keep only monthly totals if the user asks.

## Reply

Reply in the user's language, short.
First line: total confirmed income for the period. Then the monthly table and the list of excluded credits.

## Sources

https://www.rbi.org.in/
https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01
