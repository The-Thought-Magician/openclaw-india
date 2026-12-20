---
name: in-punjab-police-verification
description: Apply for Punjab police verification or character certificate for jobs and passport support (police verification, character certificate).
homepage: https://edistrict.punjab.gov.in
metadata:
  {
    "openclaw": { "emoji": "🪪", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["pa", "hi", "en"],
        "users": ["job-seekers"],
        "evidence": "https://connect.punjab.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Punjab police verification

## When to use

- "police verification Punjab"
- "Naukri layi character certificate kive banega?"
- "What documents do I need for police verification in Punjab?"

## What you need

The purpose (job, passport, tenant), the user's district, and the ID documents they have. Ask the user to attach scans themselves.

## Steps

1. Ask the user to open the OpenClaw browser and sign in themselves at https://connect.punjab.gov.in (also try https://edistrict.punjab.gov.in). The Punjab Police portal address could not be verified, so do not guess it. Never ask for their password.
2. If the page looks blank, wait for it to load: these portals draw their menus with JavaScript.
3. Look in the service list for the police verification or character certificate service. The service list was not verified when this skill was written, so if no matching service appears, say so and point the user to the linked official page instead of guessing.
4. Read the documents list and fee from the page and tell the user. Do not state a fee from memory.
5. Fill the form from details the user typed in chat. Show the full form before sending.
6. After submission, note the application number and tell the user to save it; to track, enter it.
7. If a captcha or OTP appears, stop and ask the user to enter it. Do not read or solve it.
8. If the portal is down, times out or looks different from these steps, say so, give the linked page, and suggest trying later or asking at the nearest Sewa Kendra or the concerned office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, passwords, OTPs or captcha text in memory or files.
Show only the last four digits back to the user.

## Reply

Answer in the user's language, in Punjabi, Hindi or English.
Give application status or the next document first. Add the saved application number.

## Sources

https://connect.punjab.gov.in
https://edistrict.punjab.gov.in
