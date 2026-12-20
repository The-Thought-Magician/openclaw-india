---
name: in-aadhaar-pay-seeding
description: Check which bank account is seeded with Aadhaar to receive DBT subsidy (Aadhaar seeding, NPCI mapper, DBT, bank seeding status)
homepage: https://myaadhaar.uidai.gov.in/bank-seeding-status
metadata:
  {
    "openclaw": {
      "emoji": "🏦",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "upi-payments",
      "access": "browser_login",
      "languages": [
        "hi"
      ],
      "users": [
        "rural",
        "students"
      ],
      "evidence": "https://uidai.gov.in/en/309-faqs/direct-benefit-transfer-dbt/about-dbt/12663-how-do-i-receive-benefits-under-the-govt-schemes-in-my-bank-account.html",
      "checked": "2026-12-19"
    }
  }
---

# Check Aadhaar bank seeding status

## When to use

- "DBT kis account mein aata hai?"
- "Mera Aadhaar kis bank se linked hai?"
- "Which bank account gets my subsidy money?"

## What you need

The user's own Aadhaar-registered mobile, because UIDAI sends an OTP to it.
Ask for the 12-digit Aadhaar number only at the moment the page asks for it, and never repeat it back in full.

## Steps

1. Open https://myaadhaar.uidai.gov.in/bank-seeding-status in the OpenClaw browser, on the user's own machine.
2. Tell the user to enter their Aadhaar number and the captcha shown on the page themselves, then request the OTP.
3. The OTP goes to the Aadhaar-registered mobile. The user types it in; do not read or guess it.
4. Read the result: the seeded bank name and the status (seeded or not seeded). Report only the bank name, never a full account number.
5. Fallback without a browser: the user can dial *99*99*1# from the Aadhaar-registered mobile, as listed by UIDAI. If the page is down, shows an error or has changed, say so and point to the UIDAI FAQ below. The old resident.uidai.gov.in/bank-seeding address did not load, so do not use it.
6. If the result says not seeded or shows the wrong bank, tell the user to ask the bank branch to update seeding. Do not promise a timeline.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the OTP or the Aadhaar number after the check.

## Reply

Reply in the user's language, in Hindi if they wrote Hindi.
First line: which bank is seeded, or that none is. Then one next step, for example visiting the bank to change it.

## Sources

https://myaadhaar.uidai.gov.in/bank-seeding-status
https://uidai.gov.in/en/309-faqs/direct-benefit-transfer-dbt/about-dbt/12663-how-do-i-receive-benefits-under-the-govt-schemes-in-my-bank-account.html
