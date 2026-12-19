---
name: in-mp-ration-status
description: Check MP ration card, member names, quota and shop entitlement, and explain e-KYC fixes when rashan stops (rashan card, PDS, Samagra)
homepage: https://food.mp.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🌾",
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
        "households"
      ],
      "evidence": "https://samagra.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# MP ration card and quota

## When to use

- "Ration card me naam hai ya nahi"
- "Is mahine ka rashan kitna milega"
- "Why has my ration stopped?"

## What you need

Ration card number or Samagra ID, or the head of family's name and district. The user must handle any OTP.

## Steps

1. Open https://food.mp.gov.in/ in the OpenClaw browser. If the user is not logged in, ask them to log in themselves; never ask for their password in chat.
2. Go to the section for ration card, member and quota details. Menu names can change, so look for the closest match on the home page.
3. Fill or read these fields: ration card number or Samagra ID, month. Confirm each value with the user before entering it.
4. If the card is on Samagra, https://samagra.gov.in/ is the other official page. Read member names, e-KYC status and the month's entitlement.
5. If rashan has stopped, check whether a member's e-KYC or Aadhaar seeding is pending and tell the user to complete it at the fair price shop or the food office.
6. If a captcha or OTP appears, stop and ask the user to type it or send it in chat for this one use.
7. If the site is down, slow or looks different from this guide, say so, do not guess, and give the official link so the user can try later or visit the local office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Show only the last four digits of ration card, Samagra ID and Aadhaar.

## Reply

Answer in the user's language, short. Say whether the name is on the card and the month's quota first, then the fix if something is pending.

## Sources

https://samagra.gov.in/
https://food.mp.gov.in/
