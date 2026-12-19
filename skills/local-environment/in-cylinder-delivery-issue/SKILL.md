---
name: in-cylinder-delivery-issue
description: Check an LPG cylinder booking, delivery code, subsidy and raise a complaint when delivery fails (LPG, gas cylinder, Indane, Bharat Gas, HP Gas, PAHAL)
homepage: https://cx.indianoil.in/
metadata:
  {
    "openclaw": { "emoji": "🛢️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "local-environment",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["households"],
        "evidence": "https://consumerhelpline.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# LPG cylinder delivery issue

## When to use

- "cylinder nahi aaya"
- "My LPG cylinder booking is delayed, how do I complain?"
- "Delivery code nahi mila, kya karun?"

## What you need

The gas company (Indane, Bharat Gas or HP Gas), the registered mobile or LPG ID, booking date and number.
The user must be signed in to their own gas company account in the OpenClaw browser.

## Steps

1. Ask which company supplies the connection. Do not guess.
2. For Indane, open https://cx.indianoil.in/ and ask the user to sign in (OTP typed by the user). For Bharat Gas or HP Gas, ask the user for the official site of their company; there is no open API for any of them.
3. Open the booking history and read the booking date, status, and delivery code status.
4. If the cylinder was marked delivered but not received, or the delay is long, draft a complaint with booking number, date and the distributor name.
5. Show the draft to the user and wait for yes before submitting it on the company page.
6. If the company does not respond, the National Consumer Helpline is at https://consumerhelpline.gov.in/ (1915).
7. Warn: never share the delivery code or OTP with a caller, and do not pay anyone who calls to "fix" a booking. See `in-fake-repair-number-scam`.
8. If the site is down or has changed, link the page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the LPG ID or consumer number.

## Reply

Answer in the user's language, short, key fact first.
First line: booking status. Then the complaint or next step.

## Sources

https://cx.indianoil.in/
https://consumerhelpline.gov.in/
