---
name: in-epf-challan-reminder
description: Work out monthly PF and ESIC contribution from a salary sheet and remind the 15th due date (PF challan, ECR, ESIC, contribution).
homepage: https://www.esic.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "⏰"
    },
    "india": {
      "area": "small-business",
      "access": "document",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "small employers"
      ],
      "evidence": "https://www.epfo.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# PF/ESIC monthly challan reminder

## When to use

- "is mahine PF kitna jama karna hai"
- "Calculate PF from this salary sheet"
- The user sends a salary sheet and asks the PF and ESIC due amount.

## What you need

A salary sheet with each employee's name, basic pay plus dearness allowance and gross wages, and whether the establishment is covered under EPF and ESIC. Ask for the contribution rates to use if the user does not know them.

## Steps

1. Read the sheet and list each employee's wage base for PF and for ESIC.
2. Read the current contribution rates and wage ceilings from https://www.epfo.gov.in/ and the ESIC site https://www.esic.gov.in/; do not use rates from memory. If the pages do not show them, say so and ask the user's accountant.
3. Compute employee share and employer share per person, then the totals. Show the arithmetic.
4. State the due date: the 15th of the following month, as given in the catalog; tell the user to confirm on the EPFO page for holidays and late fee rules.
5. Offer a reminder a few days before the 15th. Create it only after the user says yes.
6. This skill does not pay. The user or accountant pays through the employer portal; for portal help use `in-epf-esic-employer`.

## Privacy

Do not keep the user's identity or business papers after the task.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: total PF and ESIC due and the due date. Then a per-employee table and the reminder offer.

## Sources

https://www.epfo.gov.in/
https://www.esic.gov.in/
