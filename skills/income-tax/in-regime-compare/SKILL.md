---
name: in-regime-compare
description: Compare income tax under the old and new regime from salary, HRA, 80C and other numbers and say which costs less (old vs new regime, slab, 12 lakh)
homepage: https://www.incometaxindia.gov.in/
metadata:
  {
    "openclaw": { "emoji": "⚖️" },
    "india":
      {
        "area": "income-tax",
        "access": "document",
        "languages": ["hi", "en", "ta"],
        "users": ["elders", "parents", "salaried"],
        "evidence": "https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions",
        "checked": "2026-12-19",
      },
  }
---

# Compare old and new tax regime

## When to use

- "Old regime ya new regime, kaunsa better hai?"
- "Compare regimes for 12 lakh salary"
- "12.5 lakh pe kitna tax lagega?"

## What you need

Gross salary or Form 16, and the assessment year or financial year.
For the old regime: HRA and rent, 80C, 80D, home loan interest, NPS and other deductions. Ask only for those that apply.

## Steps

1. Read Form 16 or the numbers the user gives. Confirm the financial year.
2. Fetch the slabs, standard deduction, rebate and cess for that year from https://www.incometaxindia.gov.in/ . Do not use slabs from memory; they change.
3. Compute tax under the new regime with the deductions it allows.
4. Compute tax under the old regime with the deductions the user listed. Use `in-rent-hra` for the HRA part.
5. Show both totals, the difference, and the lines behind each, in a short table.
6. Say which is lower for these numbers. Note that the choice may depend on whether the user has business income and on how the portal allows switching; for decisions, point to a chartered accountant or the official page.

## Privacy

Do not keep the salary figures beyond this chat.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: the lower option and the amount saved. Then the two totals, then the next action. Say plainly that this is an estimate.

## Sources

https://www.incometaxindia.gov.in/
https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions
