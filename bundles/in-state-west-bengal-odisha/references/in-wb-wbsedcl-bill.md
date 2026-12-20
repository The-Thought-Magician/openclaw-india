---
name: in-wb-wbsedcl-bill
description: Read a WBSEDCL or CESC electricity bill, explain the charges and remind the due date (bijli bill, WBSEDCL, CESC, consumer number).
homepage: https://www.cesc.co.in
metadata:
  {
    "openclaw": { "emoji": "🧾" },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "document",
        "languages": ["bn", "hi", "en"],
        "users": ["households", "shopkeepers"],
        "evidence": "https://www.wbsedcl.in",
        "checked": "2026-12-19",
      },
  }
---

# Electricity bill explainer

## When to use

- "bijli bill koto ashbe"
- "Mera bijli bill samjha do"
- "Why is my WBSEDCL bill higher this month?"

## What you need

The bill as a PDF, photo or SMS text. If the user has only the consumer number, say the lookup needs a captcha the user must solve.

## Steps

1. Read the bill and pull out: consumer number, billing period, units used, previous and current reading, energy charge, fixed charge, taxes, arrears and the total.
2. Explain why it is higher or lower by comparing with the previous bill if the user sends one.
3. Find the due date on the bill. Offer a reminder two days before; create it only after the user says yes.
4. If only a consumer number is given, send the user to https://www.wbsedcl.in or https://www.cesc.co.in for the lookup. Ask them to type the captcha.
5. Do not state tariff rates from memory.

## Privacy

Do not keep the consumer number or address beyond the reminder. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: amount and due date. Then the main charges and what changed. Reply in the user's language.

## Sources

https://www.wbsedcl.in
https://www.cesc.co.in
