---
name: in-wb-property-registration
description: Estimate West Bengal stamp duty and registration fees and book a registration appointment (flat registry, e-Nathikaran, stamp duty).
homepage: https://wbregistration.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏠", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["bn", "hi", "en"],
        "users": ["property buyers"],
        "evidence": "https://wbregistration.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Property registration and stamp duty

## When to use

- "flat registry korte koto khoroch"
- "Registry ka kharcha kitna lagega?"
- "Book a registration appointment in Kolkata"

## What you need

Property type, location, deed value, buyer details if booking, and the user's login for booking. Ask for any that are missing.

## Steps

1. Open https://wbregistration.gov.in in the OpenClaw browser and find the fee calculator.
2. Enter the property type, location and value the user gave. Read the stamp duty and registration fee the calculator shows.
3. Tell the user these are the calculator's figures and may change; do not add your own rates.
4. For an appointment, ask the user to sign in, then choose the registration office and an available slot.
5. If a captcha or OTP appears, stop and ask the user to enter it. If the site is down, times out or looks different from these steps, say so, do not guess, and send the user to the linked official page to check.
6. Show the chosen office, date and slot, and book only after the Approval step.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: total estimated duty and fee from the calculator. Then the appointment option. Reply in the user's language.

## Sources

https://wbregistration.gov.in
