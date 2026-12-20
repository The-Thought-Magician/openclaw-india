---
name: in-ais-explain
description: Read an AIS or TIS PDF/JSON and summarise income by category in plain words (AIS, TIS, annual information statement, income tax).
homepage: https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ais-annual-information-statement
metadata:
  {
    "openclaw": { "emoji": "📊" },
    "india":
      {
        "area": "income-tax",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["elders", "investors", "salaried"],
        "evidence": "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ais-annual-information-statement",
        "checked": "2026-12-19",
      },
  }
---

# Explain my AIS or TIS

## When to use

- "AIS me kya kya dikha raha hai?"
- "Explain this AIS"
- The user forwards an AIS or TIS PDF, JSON or CSV.

## What you need

The AIS or TIS file (PDF, JSON or CSV) and the year. If the user does not have it, point them to the official help page below and to `in-ais-download`. If the file is unreadable, cut off or password-protected, ask for a clearer copy and the password; do not guess missing numbers.

## Steps

1. Read the file. Group entries by category: salary, interest (savings, deposits), dividend, securities and mutual fund transactions, rent, purchase or sale of property, foreign remittance, and others shown.
2. For each category give the total and the number of entries, and list the top source names. Prefer the TIS summary for totals and the AIS for the detail.
3. Note where the file shows a derived value different from the reported value; explain that the portal lets the taxpayer give feedback on an entry.
4. Flag entries that look odd: duplicates, an amount that is far larger than the user expects, or a source the user does not recognise. Suggest `in-ais-feedback`.
5. Remind the user that AIS is information reported by others, so the final return must follow the user's real income.
6. This skill explains what a document says and the official process. For a tax decision, point the user to the linked official page, the official helpline listed there, or a chartered accountant.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Do not keep the user's documents, income figures or login details after the task.

## Reply

Reply in the user's language. First line: total reported income and the biggest category. Then one line per category and the odd entries with the next action.

## Sources

https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ais-annual-information-statement
