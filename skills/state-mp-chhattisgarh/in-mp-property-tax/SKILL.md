---
name: in-mp-property-tax
description: Check and pay MP property tax or water due for a nagar nigam or nagar palika on the e-Nagarpalika portal (sampatti kar, jal kar)
homepage: https://mpenagarpalika.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🏠",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "state-mp-chhattisgarh",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "homeowners"
      ],
      "evidence": "https://mpurban.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# MP property tax and water bill

## When to use

- "Sampatti kar kitna baki hai"
- "Mere ghar ka water bill dekho"
- "Check my property tax due in Indore"

## What you need

City or local body, property ID or old assessment number, owner name. The user logs in and pays themselves.

## Steps

1. Open https://mpenagarpalika.gov.in/ in the OpenClaw browser. If the user is not logged in, ask them to log in themselves; never ask for their password in chat.
2. Go to the section for property tax or water charges payment. Menu names can change, so look for the closest match on the home page.
3. Fill or read these fields: city or local body, property ID, owner name. Confirm each value with the user before entering it.
4. Read the amount due, the year, any arrears and the last payment date. If the user wants to pay, show the amount and the payee name first and go on only after approval.
5. If a captcha or OTP appears, stop and ask the user to type it or send it in chat for this one use.
6. If the site is down, slow or looks different from this guide, say so, do not guess, and give the official link so the user can try later or visit the local office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Do not keep property IDs or payment details after the task; show only the last four digits.

## Reply

Answer in the user's language, short. Amount due and year first, then the next action. Do not claim a rebate or penalty rate; say to check the portal.

## Sources

https://mpenagarpalika.gov.in/
https://mpurban.gov.in/
