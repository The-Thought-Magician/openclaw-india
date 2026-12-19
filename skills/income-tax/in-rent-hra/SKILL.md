---
name: in-rent-hra
description: Work out HRA exemption and when a landlord PAN is needed from salary and rent figures (HRA, rent receipt, house rent allowance, landlord PAN)
homepage: https://www.incometaxindia.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🏠" },
    "india":
      {
        "area": "income-tax",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["salaried"],
        "evidence": "https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions",
        "checked": "2026-12-19",
      },
  }
---

# Work out HRA exemption

## When to use

- "HRA se kitna tax bachega?"
- "How much HRA is exempt on my salary and rent?"
- "Landlord ka PAN dena zaroori hai kya?"

## What you need

Basic salary plus DA, HRA received, rent paid per month, the months rented, and the city.
Ask whether the user chose the old or new regime, since HRA exemption applies only where the regime allows it.

## Steps

1. Confirm the regime and the financial year. If the regime does not allow HRA exemption, say so and stop.
2. Check the current rule on https://www.incometaxindia.gov.in/ . The exemption is the least of three amounts: HRA actually received; rent paid minus a share of salary; and a share of salary that depends on the city. Read the exact shares and the list of cities from the official page, not memory.
3. Compute each of the three amounts and show them. The smallest is the exempt HRA; the rest is taxable.
4. Landlord PAN: check the official page for the yearly rent limit above which the employer needs the landlord's PAN. Tell the user to give it to the employer if rent is above that.
5. Remind the user to keep rent receipts and the rental agreement. Do not draft a false receipt.

## Privacy

Do not keep the landlord's PAN or address beyond this chat.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: exempt HRA and taxable HRA. Then the three amounts, then the PAN note.

## Sources

https://www.incometaxindia.gov.in/
https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions
