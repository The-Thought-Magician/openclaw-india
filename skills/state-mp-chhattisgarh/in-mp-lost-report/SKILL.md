---
name: in-mp-lost-report
description: File an MP Police lost document or lost mobile report on the citizen portal after the user logs in (lost report, mobile kho gaya, lost phone, MP Police)
homepage: https://citizen.mppolice.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📱", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://mppolice.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# MP lost article report

## When to use

- "mobile kho gaya report"
- "lost document report kaise karein"
- "My phone is lost, file a report in MP"

## What you need

What was lost, when and where, the mobile IMEI if it is a phone, and the user's login.

## Steps

1. Open https://citizen.mppolice.gov.in/ in the OpenClaw browser. If the page shows a maintenance note or does not load, tell the user, do not guess, and suggest trying later or checking the linked official page.
2. Find the lost article or lost report option.
3. Fill the form from the details the user gave. Do not make up an IMEI or place.
4. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
5. After filing, read the report number and save the copy for the user only if they say yes. Remind the user that a lost-report copy is useful for a duplicate SIM, document or insurance claim.
6. If the page layout has changed and you cannot find the item, describe what you see and point the user to the linked official page; do not click unrelated buttons.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language (Hindi or English).
Give the report number and the next step (block SIM, request duplicate).

## Sources

https://citizen.mppolice.gov.in/
https://mppolice.gov.in/
