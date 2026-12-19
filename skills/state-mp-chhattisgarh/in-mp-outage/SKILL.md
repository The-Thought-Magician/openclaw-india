---
name: in-mp-outage
description: Register a power outage or wrong bill complaint on the MP discom portal or helpline 1912 (light nahi aa rahi, bijli complaint, wrong bill)
homepage: https://mpcz.co.in/
metadata:
  {
    "openclaw": { "emoji": "⚡", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["farmers", "households"],
        "evidence": "https://mpcz.co.in/",
        "checked": "2026-12-19",
      },
  }
---

# MP power outage or wrong bill complaint

## When to use

- "light nahi aa rahi"
- "bijli ka bill galat aaya hai"
- "Register a power cut complaint in MP"

## What you need

The consumer or service number from the bill, the address, and what is wrong (no power, low voltage, wrong bill). A photo of the bill helps.

## Steps

1. Ask for the consumer number and what the fault is. If the user sends a bill photo, read the consumer number and the bill amount from it.
2. Tell the user the helpline in the entry for this area is 1912; the user can call it for an outage. Check https://mpcz.co.in/ for any other number before giving one.
3. Open https://mpcz.co.in/ in the OpenClaw browser, find the complaint option, and fill the consumer number and fault. If it is down, tell the user to use 1912.
4. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
5. Read the complaint number that the portal shows and give it to the user.
6. If the page has changed and you cannot find the form, describe what you see and point to the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language (Hindi or English).
Give the complaint number and what to expect, then the follow-up step.

## Sources

https://mpcz.co.in/
