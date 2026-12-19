---
name: in-cg-bill-explain
description: Read a Chhattisgarh CSPDCL electricity bill PDF or SMS and explain units, charges and due date (bijli bill CG, CSPDCL, consumer number).
homepage: https://cspdcl.co.in/
metadata:
  {
    "openclaw": { "emoji": "💡" },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "document",
        "languages": ["hi"],
        "users": ["households"],
        "evidence": "https://cspdcl.co.in/",
        "checked": "2026-12-19",
      },
  }
---

# Explain a CSPDCL electricity bill

## When to use

- "bijli bill CG samjhao"
- "Is bill mein itna zyada kyun aaya?"
- "Explain this CSPDCL bill PDF"

## What you need

The bill as a PDF, photo or SMS text. If the user only has a consumer number, use `in-cg-bill-pay`.

## Steps

1. Read the bill and pull out: consumer number (show last four digits only), billing month, previous and current reading, units used, fixed and energy charges, arrears, subsidy or rebate lines, total payable and due date.
2. Explain each charge in one line. Compare units with the previous period if the bill shows it.
3. If a line is unclear or looks wrong, say so and tell the user to raise it with CSPDCL through https://cspdcl.co.in/; do not guess the cause.
4. Offer a reminder before the due date; create it only after the user says yes.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or OTPs, in memory or files; show only the last four digits back.
Keep only what the user agrees to for reminders.

## Reply

Reply in the user's language, short: total payable and due date first, then the main charges, then the next action.

## Sources

https://cspdcl.co.in/
