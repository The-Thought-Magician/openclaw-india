---
name: in-marketplace-payout-explain
description: Read an Amazon, Flipkart or Meesho seller payout report and explain deductions, returns and TCS (payout kam, settlement, commission).
homepage: https://supplier.meesho.com/
metadata:
  {
    "openclaw": { "emoji": "💰" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["online sellers", "women home sellers"],
        "evidence": "https://supplier.meesho.com/",
        "checked": "2026-12-19",
      },
  }
---

# Explain a marketplace payout

## When to use

- "Meesho ka payment kam kyun aaya"
- "Explain the deductions in this Flipkart settlement report."
- The user forwards a payout sheet, PDF or screenshot.

## What you need

The payout or settlement report (PDF, Excel, CSV or screenshot) and the marketplace name. Ask which payout the user expected and the amount they got, if not clear.

## Steps

1. Read the report. Pull out for each order or in total: order value, commission or fees, shipping or fulfilment charges, returns and cancellations, penalties, GST on fees, TCS, TDS and any other adjustment.
2. Compute: expected amount minus all deductions and compare with the amount received. Show the working line by line.
3. Name each deduction in plain words, for example "return: order amount taken back". Flag any line that looks odd: a double charge, a return charged after delivery, or a fee not in the seller's fee schedule.
4. Use only the report and the marketplace's own seller pages (for Meesho, https://supplier.meesho.com/) for the meaning of a fee. If the fee rate is not in the report, say to check the fee schedule in the seller panel.
5. If a deduction looks wrong, offer to draft a support ticket with the `in-marketplace-return-dispute` skill.
6. TCS and TDS are credits the seller can claim in returns; explain that, and give no tax advice. Point to a CA for filing.

## Privacy

Do not keep buyer names, addresses or phone numbers from the report.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Say how much was expected, how much came, the gap, then the top reasons for the gap, then the next action.

## Sources

https://supplier.meesho.com/
