---
name: in-cbse-result-check
description: Check a CBSE Class 10 or 12 result by roll number and explain marks, grades and next steps (CBSE result, roll number, DigiLocker, UMANG)
homepage: https://results.cbse.nic.in
metadata:
  {
    "openclaw": {
      "emoji": "📊",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "school-education",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "parents",
        "students"
      ],
      "evidence": "https://news.careers360.com/cbse-class-12-result-2026-digilocker-umang-ivrs-cbse-gov-in-alternate-ways/amp",
      "checked": "2026-12-19"
    }
  }
---

# CBSE result check

## When to use

- "Meri CBSE 12th ka result batao, roll 1234567"
- "CBSE result kab aayega?"
- "Check my Class 10 CBSE result"

## What you need

Class (10 or 12), year, roll number, school number, centre number or admit card ID as the form asks.
Ask for any that are missing. These are exam IDs, not Aadhaar.

## Steps

1. Ask for the class, roll number and the other IDs the result form needs.
2. Open https://results.cbse.nic.in with the OpenClaw browser. If it fails, try https://cbseresults.nic.in. No login is needed; fields are roll number, school number and centre or admit card ID as shown.
3. If a captcha shows, ask the user to type it. Do not try to solve it.
4. On results day the sites are often slow or down. If both fail, do not retry in a loop; tell the user the other official routes are SMS, IVRS, UMANG and DigiLocker, and offer `in-digilocker-marksheet`.
5. If the result loads, read the subject marks, grades and pass status. Explain compartment or improvement options only if shown, then offer `in-compartment-supplementary`.
6. If the user only asks when results come, say the date is announced by CBSE; check the official site, and do not guess a date.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the roll number after the answer unless the user asks.

## Reply

Answer in the user's language, short, with the key fact first, then the next action.

## Sources

https://results.cbse.nic.in
https://cbseresults.nic.in
