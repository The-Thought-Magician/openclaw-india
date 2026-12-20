---
name: in-punjab-police-complaint
description: Guide a Punjab Police complaint or FIR copy via Connect Punjab or the police portal (FIR copy, complaint, thana, online FIR).
homepage: https://edistrict.punjab.gov.in
metadata:
  {
    "openclaw": { "emoji": "🛡️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["pa", "hi", "en"],
        "users": ["everyone", "women"],
        "evidence": "https://connect.punjab.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Punjab Police complaint/FIR status

## When to use

- "FIR copy Punjab"
- "Mainu thane ch complaint online karni hai"
- "How do I get a copy of my FIR in Punjab?"

## What you need

Whether the user wants to file a complaint or get an FIR copy, the district or police station, and the FIR or complaint number if they have one.

## Steps

1. Ask the user to open the OpenClaw browser and sign in themselves at https://connect.punjab.gov.in (also try https://edistrict.punjab.gov.in). The Punjab Police portal address could not be verified, so do not guess it. Never ask for their password.
2. If the page looks blank, wait for it to load: these portals draw their menus with JavaScript.
3. Look in the service list for the police complaint or FIR copy service. The service list was not verified when this skill was written, so if no matching service appears, say so and point the user to the linked official page instead of guessing.
4. For an FIR copy, ask for the FIR number, year and police station, and read the result shown.
5. For a complaint, draft the facts in order (date, place, what happened, who) and show the draft first.
6. In an emergency or a crime in progress, tell the user to contact the police or emergency services immediately. Do not use the portal for that.
7. Say that some offences must be reported at the police station in person; for a complaint outcome, the police decide.
8. If a captcha or OTP appears, stop and ask the user to enter it. Do not read or solve it.
9. If the portal is down, times out or looks different from these steps, say so, give the linked page, and suggest trying later or asking at the nearest Sewa Kendra or the concerned office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, passwords, OTPs or captcha text in memory or files.
Show only the last four digits back to the user.

## Reply

Answer in the user's language, in Punjabi, Hindi or English.
Give the FIR or complaint status or the exact next step first. Add the number the user must keep.

## Sources

https://connect.punjab.gov.in
https://edistrict.punjab.gov.in
