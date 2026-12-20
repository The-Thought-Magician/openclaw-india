---
name: in-fake-ngo-donation
description: Verify an NGO or charity appeal on NITI Aayog NGO Darpan before donating (fake donation, NGO check, crowdfunding, WhatsApp donation link)
homepage: https://ngodarpan.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🤝",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "scams-safety",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "everyone"
      ],
      "evidence": "https://ngodarpan.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Fake donation or charity appeal check

## When to use

- "Is this NGO real?"
- "WhatsApp pe donation link aaya hai, sahi hai kya?"
- The user shares an NGO name, a payment link or a poster asking for donations.

## What you need

The NGO name, its state and the payment link or UPI ID asked for.

## Steps

1. Open https://ngodarpan.gov.in in the OpenClaw browser.
2. Use the page's search for the NGO name and state. If a captcha appears, ask the user to type it or send it in chat.
3. Read the entry: registered name, state, registration details and address. If it is not found, say so; an NGO missing from the list is not proof of fraud but needs more checks.
4. Check the payment target: a donation should go to an account in the NGO's registered name, not a personal UPI ID or a number sent by WhatsApp.
5. Warn about urgency, emotional photos with no source, and links forwarded in groups.
6. If the page is down or changed, say so and ask the user to retry later at the same link.
7. Do not make any payment for the user. If money was lost, suggest `in-file-ncrp-complaint`.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's card or UPI details.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short.
First line: found on NGO Darpan or not found. Then the one thing to check before donating.

## Sources

https://ngodarpan.gov.in
