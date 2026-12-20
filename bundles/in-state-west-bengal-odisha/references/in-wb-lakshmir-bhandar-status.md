---
name: in-wb-lakshmir-bhandar-status
description: Check whether the Lakshmir Bhandar monthly payment was credited and why it is held in West Bengal (Lakshmir Bhandar status, taka ashe ni, DBT).
homepage: https://socialsecurity.wb.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "💰",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "state-west-bengal-odisha",
      "access": "browser_login",
      "languages": [
        "bn",
        "hi",
        "en"
      ],
      "users": [
        "low-literacy users",
        "rural",
        "women"
      ],
      "evidence": "https://cm.wb.gov.in/ncmo/publication/Book%202024.pdf",
      "checked": "2026-12-19"
    }
  }
---

# Lakshmir Bhandar payment status

## When to use

- "amar Lakshmir Bhandar taka ashe ni keno?"
- "Lakshmir Bhandar status check"
- "Lakshmir Bhandar ka paisa kyon ruka hai?"

## What you need

The application ID or registered mobile number. The user signs in with their own OTP.

## Steps

1. Open https://socialsecurity.wb.gov.in and find the application status page. There is no open API. If the site does not load or times out, do not retry in a loop; tell the user the portal is down and to try later.
2. Ask the user to log in with the application ID or mobile OTP themselves.
3. Read the status and any remark, such as pending verification, bank mismatch or rejection reason.
4. Credit is confirmed only by the user's bank SMS or passbook; say so, because the portal may not show payments.
5. If the application is held, explain the shown reason and tell the user to visit the BDO or municipality office, or file a grievance with `in-wb-cm-grievance`.
6. The state publication in Sources could not be opened on 2026-12-19; do not quote enrolment figures from it.
7. If a captcha appears, ask the user to read it from the screen and type it in chat; never try to solve it yourself.
8. If the page layout has changed and a field or link is missing, stop, describe what you see, and point the user to the official page in Sources.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Show application, Aadhaar and bank numbers back only as the last four digits.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or what is missing), then the next action. Say that portal details can change and that the official page is the final word.

## Sources

https://socialsecurity.wb.gov.in
https://cm.wb.gov.in/ncmo/publication/Book%202024.pdf
