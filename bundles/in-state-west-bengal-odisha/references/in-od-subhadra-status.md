---
name: in-od-subhadra-status
description: Check Subhadra Yojana payment status, Aadhaar and bank seeding and rejection reason for Odisha women (Subhadra status, Subhadra taka, DBT).
homepage: https://subhadra.odisha.gov.in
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
        "or",
        "hi",
        "en"
      ],
      "users": [
        "low-literacy users",
        "rural",
        "women"
      ],
      "evidence": "https://dailypioneer.com/india/odisha-transfers-over-rs-20648-cr-to-1-cr-women-under-subhadra-yojana",
      "checked": "2026-12-19"
    }
  }
---

# Subhadra Yojana payment status

## When to use

- "Subhadra taka asilani kain?"
- "Subhadra status dekha"
- "Mera Subhadra ka paisa kyon nahi aaya?"

## What you need

The application number or Aadhaar-linked details the portal asks for. Ask the user to type any Aadhaar number or OTP themselves.

## Steps

1. Open https://subhadra.odisha.gov.in and go to the beneficiary or application status page. There is no open API. If the site does not load or times out, do not retry in a loop; tell the user the portal is down and to try later.
2. Ask the user for the application number or the details the page asks for. Enter only what the user gave you.
3. Read the status: approved, rejected, or pending field verification, and any reason shown.
4. If the status mentions Aadhaar or bank seeding, tell the user to visit their bank to link Aadhaar and enable DBT, and to confirm the account at the portal.
5. If it is pending verification or rejected, offer the grievance route with the `in-od-subhadra-grievance` skill.
6. Payment credit is confirmed only by the bank SMS or passbook; say so if the portal shows no payment detail.
7. If a captcha appears, ask the user to read it from the screen and type it in chat; never try to solve it yourself.
8. If the page layout has changed and a field or link is missing, stop, describe what you see, and point the user to the official page in Sources.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Show Aadhaar and bank account numbers back only as the last four digits.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or what is missing), then the next action. Say that portal details can change and that the official page is the final word.

## Sources

https://subhadra.odisha.gov.in
https://dailypioneer.com/india/odisha-transfers-over-rs-20648-cr-to-1-cr-women-under-subhadra-yojana
