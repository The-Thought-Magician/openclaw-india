---
name: in-punjab-health-card
description: Explain the Mukh Mantri Sehat Bima card, the Rs 10 lakh cover and where to enrol in Punjab (sehat card, health insurance, SHA Punjab).
homepage: https://sha.punjab.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏥" },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "document",
        "languages": ["pa", "hi", "en"],
        "users": ["families"],
        "evidence": "https://sha.punjab.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Mukh Mantri Sehat Bima card

## When to use

- "sehat card kive banega"
- "Sehat Bima card layi ki documents chahide?"
- "Which hospitals accept the Punjab health card?"

## What you need

The family's district and which documents they already hold. If the user sends a card or letter, read it.

## Steps

1. Open https://sha.punjab.gov.in with web_fetch and look for scheme details, eligibility, the enrolment process and the hospital list.
2. The scheme details were not read when this skill was written. Tell the user what the page shows; if it shows nothing useful, say to check the page directly.
3. Enrolment happens at hospitals and Sewa Kendras. Do not name a specific document list or cover amount beyond what the page or the user's document says.
4. If the user sends a card, letter or SMS, read the beneficiary name, card number (last four digits only) and any validity line, and explain it.
5. If the site is down or has changed, say so and give the link.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, passwords, OTPs or captcha text in memory or files.
Show only the last four digits back to the user.

## Reply

Answer in the user's language, in Punjabi, Hindi or English.
Say what the official page says about eligibility and enrolment, then where to go next (hospital or Sewa Kendra).

## Sources

https://sha.punjab.gov.in
