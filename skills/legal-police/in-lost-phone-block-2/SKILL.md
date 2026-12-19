---
name: in-lost-phone-block-2
description: Block a lost or stolen phone using the CEIR portal of Sanchar Saathi and know the police report to file (lost phone, IMEI block, CEIR, phone chori)
homepage: https://ceir.sancharsaathi.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "📱",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "legal-police",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "everyone",
        "students"
      ],
      "evidence": "https://sancharsaathi.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# Block lost/stolen phone

## When to use

- "Phone chori ho gaya, block kaise karun?"
- "My phone is stolen, block the IMEI on CEIR"
- "Mobile kho gaya hai, number bhi band karwana hai"

## What you need

The phone's IMEI (15 digits; on the box, the bill, or dial *#06# on another phone with the same account), phone number, make and model, date, place and a police report or complaint number if the user has one.
A second mobile number that can receive the OTP.

## Steps

1. Ask for the IMEI, make, model, date and place of loss. If the user has no IMEI, check the box, the bill, or the Google or Apple account page.
2. Ask whether a police report exists. If not, tell the user to file a report first (see `in-lost-report`); the CEIR form asks for the report or complaint number.
3. Open https://ceir.sancharsaathi.gov.in/ in the OpenClaw browser on the user's machine and choose the lost or stolen block option.
4. Fill the form with the details the user confirmed: IMEI, phone details, loss date and place, report number, owner details and the working mobile number.
5. Ask the user to type the OTP sent to the working number and any captcha themselves.
6. Note the request ID shown and give it to the user. Explain that it can be used later to unblock the phone if it is found.
7. If the site is down or has changed, say so, give the link https://sancharsaathi.gov.in/ and ask the user to try later. Advise calling the operator to block the SIM and to change passwords and UPI apps.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Keep only the request ID if the user asks. Do not keep the IMEI or ID proofs. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language. First line: request submitted with the request ID, or not yet. Then what to do about the SIM and apps.

## Sources

https://ceir.sancharsaathi.gov.in/
https://sancharsaathi.gov.in/
