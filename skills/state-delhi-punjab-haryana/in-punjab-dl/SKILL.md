---
name: in-punjab-dl
description: Guide Punjab driving licence, learner licence slot and RC transfer on Parivahan (DL, learner licence, RC transfer, Sarathi, Vahan).
homepage: https://echallan.parivahan.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚗", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["pa", "hi", "en"],
        "users": ["drivers", "students"],
        "evidence": "https://parivahan.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Punjab driving licence/RC

## When to use

- "licence di fees"
- "Mera learner licence kaise banega Punjab mein?"
- "How do I transfer my vehicle RC in Punjab?"

## What you need

The service wanted (learner licence, driving licence, renewal or RC transfer) and any application number. Ask for it if missing.

## Steps

1. Ask the user to open the OpenClaw browser and sign in themselves at https://parivahan.gov.in. Never ask for their password.
2. If the page looks blank, wait for it to load: these portals draw their menus with JavaScript.
3. Look in the service list for the licence or vehicle service the user needs. The service list was not verified when this skill was written, so if no matching service appears, say so and point the user to the linked official page instead of guessing.
4. Choose the state Punjab if the portal asks, then open the service. Read the documents list and fees from the page and tell the user; never quote fees from memory.
5. For a test or appointment slot, read the dates shown after login and ask the user which one they want.
6. Fill only fields the user has told you. Leave unknown fields empty and ask.
7. Challan questions go to https://echallan.parivahan.gov.in; open it the same way.
8. If a captcha or OTP appears, stop and ask the user to enter it. Do not read or solve it.
9. If the portal is down, times out or looks different from these steps, say so, give the linked page, and suggest trying later or asking at the nearest Sewa Kendra or the concerned office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, passwords, OTPs or captcha text in memory or files.
Show only the last four digits back to the user.

## Reply

Answer in the user's language, in Punjabi, Hindi or English.
Name the service and the first document or step needed. Then list the fee shown on the page, with the page link. Say if the portal had no Punjab-specific page.

## Sources

https://parivahan.gov.in
https://echallan.parivahan.gov.in
