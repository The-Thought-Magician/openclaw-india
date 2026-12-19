---
name: in-tg-power-bill-explain
description: Explain a TGSPDCL or TGNPDCL electricity bill: units, slabs, charges and due date, from a forwarded bill or service number (current bill, electricity bill).
homepage: https://tgnpdcl.com
metadata:
  {
    "openclaw": { "emoji": "💡" },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "document",
        "languages": ["te", "en"],
        "users": ["households", "shopkeepers"],
        "evidence": "https://tgsouthernpower.org",
        "checked": "2026-12-19",
      },
  }
---

# TGSPDCL/TGNPDCL bill explain and due date

## When to use

- "Current bill entha vachindhi"
- "bill ardham kaale"
- "Bijli ka bill samjhao"
- "కరెంట్ బిల్ ఎందుకు ఎక్కువ వచ్చింది"

## What you need

The bill as a PDF, photo or SMS text. If the user only has the service number, say the public bill page needs a captcha, which the user must type.

## Steps

1. Read the bill and pull out: consumer or service number (last four digits only), billing month, previous and current meter reading, units used, each charge line, arrears, total and due date.
2. Explain each line in simple words, and the units used against the previous month if the user sends it.
3. If only a service number is given, open https://tgsouthernpower.org (southern districts) or https://tgnpdcl.com (northern districts) with web_fetch or the browser, find the bill view by service number, and ask the user to type the captcha.
4. If the bill looks wrong (for example the reading is lower than the last one), say so and suggest raising a complaint with the discom through its official site.
5. Never state tariff slab rates from memory; use only what the bill or the official page shows.
6. If the page is down or changed, say so and link the official page.

## Privacy

Do not keep the full service number, address or phone number from the bill.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits.

## Reply

Answer in the user's language, in Telugu, Hindi or English as they wrote.
Put the key fact first (status, amount, date or answer), then the next action.
Keep it short.

## Sources

https://tgsouthernpower.org
https://tgnpdcl.com
