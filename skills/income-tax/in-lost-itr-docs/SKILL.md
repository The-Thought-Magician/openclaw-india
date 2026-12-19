---
name: in-lost-itr-docs
description: Retrieve past ITR acknowledgements, ITR-V, filed returns and computation from the income tax portal (old ITR copy, lost acknowledgement)
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🗂️",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "income-tax",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "salaried",
        "students"
      ],
      "evidence": "https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions",
      "checked": "2026-12-19"
    }
  }
---

# Retrieve past ITR acknowledgements

## When to use

- "Pichle saal ka ITR chahiye"
- "ITR-V kho gaya, dobara kaise milega?"
- "Download my last 3 years returns"

## What you need

The user's logged-in browser on the income tax portal and the assessment years wanted. If the user cannot log in, say so and share the portal's forgot-password option.

## Steps

1. Open https://www.incometax.gov.in/ and ask the user to log in.
2. Go to e-File > Income Tax Returns > View Filed Returns and choose each assessment year the user wants.
3. Download the acknowledgement or ITR-V and the filed return (PDF or JSON) for each year; menu names can change, so use the portal's search if you cannot find them.
4. For tax paid and TDS, say Form 26AS and AIS are on the portal after login.
5. If a year is not shown, say it may not be filed, or may be older than the portal lists; do not guess. Tell the user to try the portal's help page or ask a Chartered Accountant.
6. If a captcha or OTP appears, stop and ask the user to enter it. If the portal is down, shows an error, or a page looks different from these steps, tell the user, share the link, and ask them to retry later; do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store the user's portal password, OTP, full PAN, Aadhaar or bank account numbers in memory or files; show only the last four digits back.
Do not save downloaded returns or notices beyond the current task unless the user asks.

## Reply

Answer in the user's language, short.
First line: which years you found and downloaded. Then which are missing and where to try next.

## Sources

https://www.incometax.gov.in/
