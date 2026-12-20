---
name: in-mp-rcms-case
description: Check an MP revenue court case hearing date and status on RCMS (tehsildar court, SDM, revenue case, bhumi vivad, next hearing date)
homepage: https://rcms.mp.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "⚖️",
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
        "farmers"
      ],
      "evidence": "https://services.india.gov.in/service/detail/check-online-land-records-madhya-pradesh",
      "checked": "2026-12-19"
    }
  }
---

# MP revenue court case status

## When to use

- "Tehsildar court case ki agli tareekh kya hai"
- "Revenue case status MP"
- "When is my next revenue court hearing?"

## What you need

Case number, court, district and year, or the party's name. The public lookup may not need a login.

## Steps

1. Open https://rcms.mp.gov.in/ in the OpenClaw browser. If the user is not logged in, ask them to log in themselves; never ask for their password in chat.
2. Go to the section for case status or cause list search. Menu names can change, so look for the closest match on the home page.
3. Fill or read these fields: district, court, case number and year, or party name. Confirm each value with the user before entering it.
4. If a captcha or OTP appears, stop and ask the user to type it or send it in chat for this one use.
5. If the site is down, slow or looks different from this guide, say so, do not guess, and give the official link so the user can try later or visit the local office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Do not keep party names or khasra numbers beyond the task.

## Reply

Answer in the user's language, short. Next hearing date and court first, then the stage of the case. This is information only, not legal advice; for decisions point to a lawyer or the court office.

## Sources

https://rcms.mp.gov.in/
https://services.india.gov.in/service/detail/check-online-land-records-madhya-pradesh
