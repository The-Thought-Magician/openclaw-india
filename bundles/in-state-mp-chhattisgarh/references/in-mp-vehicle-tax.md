---
name: in-mp-vehicle-tax
description: Check road tax and permit dues for MP vehicles on the transport department site (gaadi ka tax, road tax, permit, RTO)
homepage: https://transport.mp.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🚗",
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
        "transporters",
        "vehicle-owners"
      ],
      "evidence": "https://transport.mp.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# MP vehicle tax and permit

## When to use

- "Gaadi ka tax kitna baki hai"
- "Mere truck ka permit check karo"
- "Is my road tax paid for this vehicle?"

## What you need

The vehicle registration number and, if the portal asks, the last digits of the chassis or engine number.

## Steps

1. Open https://transport.mp.gov.in/ in the OpenClaw browser. If the user is not logged in, ask them to log in themselves; never ask for their password in chat.
2. Go to the section for vehicle tax and permit status. Menu names can change, so look for the closest match on the home page.
3. Fill or read these fields: vehicle registration number, chassis or engine last digits. Confirm each value with the user before entering it.
4. Read the tax paid up to date, any dues and the permit validity. If the user wants to pay, show the amount and payee and wait for approval.
5. If a captcha or OTP appears, stop and ask the user to type it or send it in chat for this one use.
6. If the site is down, slow or looks different from this guide, say so, do not guess, and give the official link so the user can try later or visit the local office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Show only the last four digits of the chassis and engine number.

## Reply

Answer in the user's language, short. Dues or paid-up date first, then the next action. Do not quote tax rates; say to check the portal.

## Sources

https://transport.mp.gov.in/
