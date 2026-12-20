---
name: in-delhi-challan
description: Check pending traffic challans for a vehicle on the national e-Challan portal and explain how to pay or contest (e-challan, Delhi traffic police).
homepage: https://echallan.parivahan.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🚦",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "state-delhi-punjab-haryana",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "drivers",
        "salaried"
      ],
      "evidence": "https://echallan.parivahan.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Delhi traffic challan check

## When to use

- "DL1CAB1234 ka challan check karo"
- "Do I have any pending challan on my car?"
- "Challan galat laga hai, contest kaise karu?"

## What you need

The vehicle registration number, and the chassis or engine digits if the portal asks. The portal uses a captcha and OTP.

## Steps

1. Open https://echallan.parivahan.gov.in and choose the option to check challan status by vehicle number.
2. Enter the vehicle number. Ask the user to type the captcha, and any OTP, themselves.
3. Read each challan shown: number, date, place, offence, amount and status. Do not guess any amount that is not shown.
4. To pay or contest, tell the user to use the options on the portal. Do not pay for them. The Delhi Traffic Police site could not be reached when this was checked, so do not link it.
5. If the portal is down, shows a captcha or OTP, or no longer looks like these steps, do not guess: tell the user, ask them to type the captcha or OTP themselves, and give the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Keep only the last four characters of the vehicle number if you must remember it. Keep only what the user asks you to remember.

## Reply

Reply in the user's language, short, with the key fact first. First line: number of pending challans and the total shown. Then each challan, then the next action.

## Sources

https://echallan.parivahan.gov.in
