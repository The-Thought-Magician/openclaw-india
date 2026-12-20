---
name: in-e-challan-vehicle
description: Find traffic challans on a vehicle number and pay after approval (challan check, e-challan, gaadi ka challan, Parivahan).
homepage: https://echallan.parivahan.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🚦", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["drivers", "salaried"],
        "evidence": "https://echallan.parivahan.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Check and pay vehicle challan

## When to use

- "Meri gaadi ka challan check karo"
- "Check pending challans on my bike MH12AB1234"
- "Is there any e-challan on this car number?"

## What you need

The vehicle number, and the challan number or driving licence number if the user has one.
The user must type the captcha and any OTP.

## Steps

1. Open https://echallan.parivahan.gov.in/ in the OpenClaw browser and choose to check challan status by vehicle number.
2. Enter the vehicle number as given and the details the page asks for. A captcha appears: If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
3. Read the result: challan number, date, place, offence, amount and status. If there are none, say so.
4. If there are pending challans, list them and ask which to pay. Paying is optional; some challans may be contested, and the page explains how.
5. To pay, show the challan, the amount and the payment page and wait for approval (see Approval). The user completes payment.
6. Keep the receipt the page gives and offer to save it. If the page is down, has changed, or does not show what you need, say so, link the official page and ask the user to check it there. Do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Keep only the last four characters of the vehicle number in notes. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: number of pending challans and total amount. Then each challan on a line, and the next step.

## Sources

https://echallan.parivahan.gov.in/
