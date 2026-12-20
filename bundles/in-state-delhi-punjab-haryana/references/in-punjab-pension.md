---
name: in-punjab-pension
description: Check Punjab old-age, widow and disability pension eligibility and payment status on Connect Punjab (pension, buddhapa pension, vidhwa pension).
homepage: https://edistrict.punjab.gov.in
metadata:
  {
    "openclaw": { "emoji": "👵", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["pa", "hi", "en"],
        "users": ["elders", "widows"],
        "evidence": "https://connect.punjab.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Punjab old-age/widow/disability pension

## When to use

- "buddhapa pension"
- "Meri vidhwa pension band ho gayi, status dekho"
- "Am I eligible for old-age pension in Punjab?"

## What you need

Which pension (old-age, widow or disability), and the applicant's age or category. The user signs in with their own login.

## Steps

1. Ask the user to open the OpenClaw browser and sign in themselves at https://connect.punjab.gov.in (also try https://edistrict.punjab.gov.in). Never ask for their password.
2. If the page looks blank, wait for it to load: these portals draw their menus with JavaScript.
3. Look in the service list for the social security pension service (old-age, widow, disability). The service list was not verified when this skill was written, so if no matching service appears, say so and point the user to the linked official page instead of guessing.
4. Open the pension service and read the eligibility and documents list from the page. Do not state age limits or amounts from memory.
5. To check status, ask the user for their application or pension ID; read the status shown after login.
6. Fill an application form only with details the user gave you.
7. If a captcha or OTP appears, stop and ask the user to enter it. Do not read or solve it.
8. If the portal is down, times out or looks different from these steps, say so, give the linked page, and suggest trying later or asking at the nearest Sewa Kendra or the concerned office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, passwords, OTPs or captcha text in memory or files.
Show only the last four digits back to the user.

## Reply

Answer in the user's language, in Punjabi, Hindi or English.
First line: the status or eligibility result from the page. Then the next document or action.

## Sources

https://connect.punjab.gov.in
https://edistrict.punjab.gov.in
