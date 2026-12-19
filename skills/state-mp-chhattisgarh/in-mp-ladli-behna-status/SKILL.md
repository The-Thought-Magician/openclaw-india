---
name: in-mp-ladli-behna-status
description: Check Ladli Behna application and payment status and explain Aadhaar-Samagra e-KYC and bank DBT fixes (ladli behna, kist, DBT, Samagra ID)
homepage: https://cmladlibahna.mp.gov.in/
metadata:
  {
    "openclaw": { "emoji": "👩", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["women", "households"],
        "evidence": "https://cmladlibahna.mp.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Ladli Behna status and e-KYC

## When to use

- "ladli behna ka paisa aaya kya"
- "ladli behna ki kist kab aayegi"
- "Check my Ladli Behna application status"

## What you need

The Samagra ID or application ID. Status is looked up by Samagra or application ID; there is no open API and the user must type any OTP.

## Steps

1. Open https://cmladlibahna.mp.gov.in/ in the OpenClaw browser. If the page shows a maintenance note or does not load, tell the user, do not guess, and suggest trying later or checking the linked official page.
2. Open the application status or payment status page.
3. Enter the application or Samagra ID the user gave.
4. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
5. Read the application status, last payment date and amount as shown, and any e-KYC or bank DBT note. If the page asks for e-KYC, explain it is Aadhaar-Samagra e-KYC and that the bank account must be Aadhaar-seeded for DBT, as the official page says. Do not promise a payment date.
6. If the page layout has changed and you cannot find the item, describe what you see and point the user to the linked official page; do not click unrelated buttons.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language (Hindi or English).
State the status and last payment shown, then what to fix (e-KYC or bank seeding), then where to go (the ward, panchayat or anganwadi office, if the page says so).

## Sources

https://cmladlibahna.mp.gov.in/
