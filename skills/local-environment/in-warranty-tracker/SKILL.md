---
name: in-warranty-tracker
description: Read an appliance invoice or warranty card and give the warranty end date and AMC renewal reminders (warranty, bill, AMC, invoice).
homepage: https://consumerhelpline.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🧾"
    },
    "india": {
      "area": "local-environment",
      "access": "document",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "households"
      ],
      "evidence": "https://consumerhelpline.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# Warranty and AMC tracker

## When to use

- "fridge ki warranty kab tak hai?"
- "Read this invoice and tell me when the warranty ends"
- "AC ka AMC kab renew karna hai?"

## What you need

A photo or PDF of the invoice or warranty card, with the brand's warranty terms if separate.

## Steps

1. Read the invoice: product, brand, model, serial number, purchase date, seller and amount.
2. Find the warranty period on the card or invoice. Compute the end date from the purchase date and show the arithmetic. If the period is not printed, say so and ask the user to check the brand's terms.
3. Note any separate warranty on the compressor or motor, if the card says so.
4. For AMC, read the start and end dates from the AMC document.
5. Offer reminders 30 days before the end date. Create them only after the user says yes.
6. If the brand has a registration portal, ask the user to open the brand's own page; do not guess a link. For a dispute, point to https://consumerhelpline.gov.in/.

## Privacy

Do not keep serial numbers, phone numbers or addresses from the invoice.
Keep only product, brand and end date if the user agrees to reminders.

## Reply

Reply in the user's language. First line: warranty ends on the date. Then product and AMC. End with 'Want a reminder?'.

## Sources

https://consumerhelpline.gov.in/
