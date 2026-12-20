---
name: in-punjab-property-tax
description: Explain Punjab property tax and water bill dues and One Time Settlement rebate on Connect Punjab (property tax, ULB, OTS, Ludhiana).
homepage: https://edistrict.punjab.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏠", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["pa", "hi", "en"],
        "users": ["homeowners"],
        "evidence": "https://connect.punjab.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Punjab property tax/water bill (ULB)

## When to use

- "property tax Ludhiana"
- "Mera property tax kinna baaki hai?"
- "Is there an OTS rebate on property tax in Punjab?"

## What you need

The city or municipal body, property ID or owner name, and which bill (property tax or water). A past bill or notice helps.

## Steps

1. Ask the user to open the OpenClaw browser and sign in themselves at https://connect.punjab.gov.in (also try https://edistrict.punjab.gov.in). Never ask for their password.
2. If the page looks blank, wait for it to load: these portals draw their menus with JavaScript.
3. Look in the service list for the property tax or water bill service for the user's city. The service list was not verified when this skill was written, so if no matching service appears, say so and point the user to the linked official page instead of guessing.
4. Search the property by the ID or owner name the user gave. Read the dues, year, interest and rebate lines.
5. For an OTS or rebate, read the terms and last date from the page itself. Never quote a deadline from memory.
6. Show the user the total due and wait for their decision. Never pay for them.
7. If a captcha or OTP appears, stop and ask the user to enter it. Do not read or solve it.
8. If the portal is down, times out or looks different from these steps, say so, give the linked page, and suggest trying later or asking at the nearest Sewa Kendra or the concerned office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, passwords, OTPs or captcha text in memory or files.
Show only the last four digits back to the user.

## Reply

Answer in the user's language, in Punjabi, Hindi or English.
Give the total due, the year and any rebate first. Then say whether the user should pay or check with the municipal office.

## Sources

https://connect.punjab.gov.in
https://edistrict.punjab.gov.in
