---
name: in-punjab-challan
description: Check traffic challans for a Punjab vehicle on the Parivahan e-challan page (PB10 challan, e-challan, traffic fine, vehicle number)
homepage: https://echallan.parivahan.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚦", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["pa", "hi", "en"],
        "users": ["drivers"],
        "evidence": "https://parivahan.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Punjab challan check

## When to use

- "PB10 challan"
- "ਮੇਰੀ ਗੱਡੀ ਦਾ ਚਲਾਨ ਦੇਖੋ"
- "Check challan on my car PB08"

## What you need

The vehicle number, and the last digits of the chassis or engine number if the page asks.
Ask for anything missing before you start.

## Steps

1. Open https://echallan.parivahan.gov.in in the OpenClaw browser. Choose to check challan status by vehicle number.
2. Enter the vehicle number as the user gave. The user types the captcha and any OTP.
3. Read each challan: number, date, place, offence and amount, and status (pending or paid).
4. If the user wants to pay, say they must do it on the official page themselves. Never enter a payment PIN or UPI PIN.
5. If a challan looks wrong, tell the user the page's option to contest it, or to check with the traffic police.
6. If the page is down, times out or looks different from these steps, do not guess. Tell the user, give the official link and ask them to try later or check the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep chassis or engine numbers; show only the last four digits of the vehicle number if saving anything.

## Reply

Reply in the user's language, short, with the key fact first.
First line: number of pending challans and total amount, then the next step.
Do not give legal advice; for decisions point to the official office.

## Sources

https://echallan.parivahan.gov.in
https://parivahan.gov.in
