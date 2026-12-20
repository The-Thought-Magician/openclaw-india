---
name: in-punjab-ration
description: Check Punjab ration card, Atta-Dal scheme eligibility, e-KYC and status on Connect Punjab (ration card, atta dal, e-KYC, NFSA).
homepage: https://edistrict.punjab.gov.in
metadata:
  {
    "openclaw": { "emoji": "🍚", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["pa", "hi", "en"],
        "users": ["elders", "low-income"],
        "evidence": "https://connect.punjab.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Punjab ration card and Atta-Dal

## When to use

- "atta dal scheme card"
- "Mera ration card ch e-KYC baaki hai?"
- "Am I eligible for the Atta-Dal scheme in Punjab?"

## What you need

The ration card number or family ID, and the head of family's name. Ask for what the user wants: eligibility, e-KYC or status.

## Steps

1. Ask the user to open the OpenClaw browser and sign in themselves at https://connect.punjab.gov.in (also try https://edistrict.punjab.gov.in). Never ask for their password.
2. If the page looks blank, wait for it to load: these portals draw their menus with JavaScript.
3. Look in the service list for the ration card, Atta-Dal or e-KYC service. The service list was not verified when this skill was written, so if no matching service appears, say so and point the user to the linked official page instead of guessing.
4. Read the eligibility and documents from the page. Do not state income limits or quantities from memory.
5. For status or e-KYC, enter the card number the user gave and read the result.
6. If a captcha or OTP appears, stop and ask the user to enter it. Do not read or solve it.
7. If the portal is down, times out or looks different from these steps, say so, give the linked page, and suggest trying later or asking at the nearest Sewa Kendra or the concerned office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, passwords, OTPs or captcha text in memory or files.
Show only the last four digits back to the user.

## Reply

Answer in the user's language, in Punjabi, Hindi or English.
Give the card or e-KYC status first, then what to do next.

## Sources

https://connect.punjab.gov.in
https://edistrict.punjab.gov.in
