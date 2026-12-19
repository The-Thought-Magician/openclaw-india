---
name: in-udid-card
description: Apply for or track a UDID disability card used for pension, railway concession and reservation (UDID status, Swavlamban card, divyang certificate).
homepage: https://www.swavlambancard.gov.in/
metadata:
  {
    "openclaw": { "emoji": "♿", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["disabled"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2187327",
        "checked": "2026-12-19",
      },
  }
---

# UDID disability card

## When to use

- "UDID card status"
- "divyang card kaise banwayein"
- "Track my UDID enrolment number"

## What you need

For apply: Aadhaar, passport photo, signature, disability medical documents, address proof and mobile.
For track: the enrolment number.

## Steps

1. Open https://www.swavlambancard.gov.in/ .
2. To track, find the track application option and enter the enrolment number; let the user type the captcha.
3. Read the stage: submitted, hospital assessment pending, certificate generated, card issued, and any remark.
4. To apply, use the portal's new enrolment form; fill name, address and disability details from the user's documents; user enters OTP and captcha.
5. Upload the photo, signature and documents the user sends; check size and legibility.
6. Show the filled form and wait for approval before submit. Tell the user medical assessment happens at a government hospital named by the portal.
7. If a field or page changed, stop and link the portal.
8. If a captcha, OTP or login screen appears, stop and ask the user to enter it themselves. If the page is down, shows an error or no longer matches these steps, say so, do not guess, and send the user to the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep ration card, application or enrolment numbers after the task unless the user asks.

## Reply

Answer in the user's language, short, with the key fact first (status, list or answer), then the next action.
Say plainly when you could not confirm something and link the official page.

## Sources

https://www.swavlambancard.gov.in/
https://pib.gov.in/PressReleasePage.aspx?PRID=2187327
