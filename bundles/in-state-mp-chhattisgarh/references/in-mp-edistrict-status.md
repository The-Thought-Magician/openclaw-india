---
name: in-mp-edistrict-status
description: Check any MP e-District application status from the application ID or SMS (e-District status, mpedistrict, application number, MP certificate status)
homepage: https://mpedistrict.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📋", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["rural-citizens", "students"],
        "evidence": "https://anantamias.com/edistrict-mp/",
        "checked": "2026-12-19",
      },
  }
---

# MP e-District application status

## When to use

- "mera application ka status"
- "mpedistrict application number status"
- "Check my e-District application"

## What you need

The application number, or the SMS text or receipt that has it. Ask for what is missing.

## Steps

1. Pull the application number from the SMS or receipt the user sent.
2. Open https://mpedistrict.gov.in/ in the OpenClaw browser and find the track application option.
3. Enter the application number and read the service name, the stage, the officer or office it is with, and any remark.
4. If it was returned or rejected, quote the reason and the official next step.
5. If the number is not found, ask the user to re-check it against the receipt.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser or send it in chat for this one use; never guess it.
7. If the page is down, slow or looks different from these steps, do not retry in a loop: tell the user, give the link, and suggest trying later or checking the linked official page.
8. Never invent a fee, deadline or helpline number; if the page does not show it, say to check the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or login details, in memory or files; show only the last four digits back.
Keep only what the user agrees to for a reminder.

## Reply

Answer in the user's language, short.
First line: the key fact (status, amount, date or result), then the next action.
Say when the answer comes from a page you could not open or read.

## Sources

https://mpedistrict.gov.in/
