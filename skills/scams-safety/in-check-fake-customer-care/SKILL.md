---
name: in-check-fake-customer-care
description: Find the real customer care contact of a bank or company and avoid fake numbers from search (fake customer care, helpline, refund scam)
homepage: https://www.rbi.org.in
metadata:
  {
    "openclaw": {
      "emoji": "☎️"
    },
    "india": {
      "area": "scams-safety",
      "access": "document",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "elders",
        "everyone"
      ],
      "evidence": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2223779",
      "checked": "2026-12-19"
    }
  }
---

# Find the real customer care number

## When to use

- "SBI ka asli customer care number kya hai"
- "Zomato refund ka number Google se mila"
- "Is customer care number sahi hai?"

## What you need

The company or bank name, and the number or search result the user found, as text or a screenshot.

## Steps

1. Ask which company and what the problem is. Do not say a number from memory.
2. Get the contact from the company's own official site, app or the card, passbook or bill the user already holds. Use web_fetch on the official domain only, and check that the domain is the company's real one. For banks, the RBI site https://www.rbi.org.in is a starting point to confirm the bank's official name.
3. If the user sent a number, compare it with the one on the official page. If it differs, say it is not confirmed and do not call it.
4. Warn plainly: numbers from search ads, maps listings or WhatsApp can be fake. Real support never asks for an OTP, UPI PIN, card PIN, or to install a screen-sharing app.
5. If the user already called and shared details, tell them to call their bank at once on the official number and block the card or UPI, and then use `in-bank-fraud-dispute-2`.
6. If you cannot confirm a number from an official page, say so and tell the user to check the company's official site or app.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language. First line: the confirmed official contact with where it came from, or "I could not confirm this number". Then one line of warning. End with the next action.

## Sources

https://www.rbi.org.in
https://www.pib.gov.in/PressReleasePage.aspx?PRID=2223779
