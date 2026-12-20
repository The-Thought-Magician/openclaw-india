---
name: in-punjab-registry
description: Explain Punjab property registry steps, appointment slot and e-stamp duty (registry, sale deed, stamp duty, e-stamp, tehsil).
homepage: https://edistrict.punjab.gov.in
metadata:
  {
    "openclaw": { "emoji": "📜", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["pa", "hi", "en"],
        "users": ["homebuyers"],
        "evidence": "https://connect.punjab.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Punjab registry and e-stamp

## When to use

- "registry da appointment"
- "Zameen di registry layi ki ki documents chahide?"
- "How do I book a registry slot in Punjab?"

## What you need

The property type and city or tehsil, and whether the user wants steps, a slot or a stamp duty check. A draft deed can be read if sent.

## Steps

1. Ask the user to open the OpenClaw browser and sign in themselves at https://connect.punjab.gov.in (also try https://edistrict.punjab.gov.in). Never ask for their password.
2. If the page looks blank, wait for it to load: these portals draw their menus with JavaScript.
3. Look in the service list for the registry, appointment or e-stamp service. The service list was not verified when this skill was written, so if no matching service appears, say so and point the user to the linked official page instead of guessing.
4. Read the steps, documents and stamp duty or fee from the page. Never quote the duty rate from memory.
5. For a slot, read the dates shown after login and ask the user which to book.
6. If the user sends a draft sale deed, read names, property details and price and flag missing fields. Do not give legal advice.
7. If a captcha or OTP appears, stop and ask the user to enter it. Do not read or solve it.
8. If the portal is down, times out or looks different from these steps, say so, give the linked page, and suggest trying later or asking at the nearest Sewa Kendra or the concerned office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, passwords, OTPs or captcha text in memory or files.
Show only the last four digits back to the user.

## Reply

Answer in the user's language, in Punjabi, Hindi or English.
Give the next step and the documents list first, then the fee shown on the page.

## Sources

https://connect.punjab.gov.in
https://edistrict.punjab.gov.in
