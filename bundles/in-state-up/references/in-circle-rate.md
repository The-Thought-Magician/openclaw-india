---
name: in-circle-rate
description: Estimate stamp duty and registration fee for a UP property deal using the IGRSUP circle rate (registry kharcha, circle rate, stamp duty).
homepage: https://igrsup.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🏠", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["buyers", "farmers", "nris", "rural"],
        "evidence": "https://upbhulekh.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Circle rate and stamp duty estimator

## When to use

- "registry mein kitna kharcha lagega"
- "circle rate Lucknow"
- "Estimate stamp duty for a flat in Noida"

## What you need

District, tehsil, locality or village, property type (plot, flat, agricultural, commercial), area, deal value, and buyer category if the rate page asks. Ask for what is missing.

## Steps

1. Open https://igrsup.gov.in/ in the OpenClaw browser and look for the circle rate (minimum value) page. The page content may not load or may not be readable; if so, tell the user and ask them to send the rate from the local sub-registrar office.
2. Find the rate for the district, tehsil, locality and property type. Read the rate and unit. Do not guess a rate.
3. Property value for duty is usually the higher of the deal value and the circle-rate value. Confirm this on the page or at the sub-registrar.
4. Take the stamp duty and registration fee percentages only from the official page or a notice the user sends. Multiply and show the working. If the percentages are not on the page, say to check the official page.
5. Say the result is an estimate. Concessions (for example for women buyers) vary and must be checked on the official page.
6. Do not store the user's address beyond this chat.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or the user's login details, in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or the answer), then the next action.

## Sources

https://igrsup.gov.in/
https://upbhulekh.gov.in/
