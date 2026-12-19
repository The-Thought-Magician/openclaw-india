---
name: in-tg-transport-vehicle-tax-challan
description: Check pending e-challans, road tax and RC details for a TG or AP vehicle on the official Parivahan and traffic police sites (challan, vehicle tax, RC, TS09).
homepage: https://echallan.parivahan.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚗", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en", "hi"],
        "users": ["gig workers", "vehicle owners"],
        "evidence": "https://www.deccanchronicle.com/southern-states/telangana/meeseva-on-whatsapp-launched-1918037",
        "checked": "2026-12-19",
      },
  }
---

# Vehicle tax, e-challan and registration check

## When to use

- "TS09 AB1234 challan pending ledha"
- "vehicle tax due"
- "Meri gaadi par challan hai kya?"
- "నా వాహనంపై చలాన్ ఉందా"

## What you need

The vehicle registration number. For some checks the page also asks for the last digits of the chassis or engine number; ask the user for them.

## Steps

1. Open https://echallan.parivahan.gov.in in the OpenClaw browser and choose the option to check challan status by vehicle number.
2. For Telangana traffic challans, also open https://echallan.tspolice.gov.in and check the same vehicle there.
3. Enter the vehicle number and the extra digits the page asks for.
4. If a captcha or OTP appears, ask the user to type it in the browser themselves, or to send it in chat for this one use.
5. Read each challan: number, date, place, offence and amount, and whether it is pending or paid.
6. For road tax and RC details, use the vehicle services pages on https://parivahan.gov.in as the page allows, and read what is shown.
7. If the user wants to pay, show the amount and the challan and wait for approval; the user enters any payment PIN or OTP themselves.
8. There is no open API, so do not use any third-party site that asks for the vehicle number.
9. If the page is down, slow or shows a maintenance notice, stop, tell the user it is an outage on the official side, and suggest trying again later.
10. If the page layout or field names differ from these steps, do not guess; tell the user what the page shows now and point to the linked official page.

## Approval

"Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use."

## Privacy

Show only the last four characters of the vehicle number and chassis number back to the user; do not store them.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits.

## Reply

Answer in the user's language, in Telugu, Hindi or English as they wrote.
Put the key fact first (status, amount, date or answer), then the next action.
Keep it short.

## Sources

https://echallan.parivahan.gov.in
https://echallan.tspolice.gov.in
