---
name: in-punjab-pgrs
description: Draft and track a Punjab public grievance, including the 181 CM helpline, on Connect Punjab (shikayat, grievance, 181, complaint).
homepage: https://edistrict.punjab.gov.in
metadata:
  {
    "openclaw": { "emoji": "📣", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["pa", "hi", "en"],
        "users": ["everyone"],
        "evidence": "https://connect.punjab.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Punjab grievance (CM helpline 181)

## When to use

- "181 te shikayat"
- "Meri shikayat di status ki hai?"
- "Help me write a complaint to the Punjab government about a broken road"

## What you need

The problem, department, location (village or ward, district) and any earlier complaint number. Ask for what is missing.

## Steps

1. Ask the user to open the OpenClaw browser and sign in themselves at https://connect.punjab.gov.in (also try https://edistrict.punjab.gov.in). Never ask for their password.
2. If the page looks blank, wait for it to load: these portals draw their menus with JavaScript.
3. Look in the service list for the grievance or complaint service. The service list was not verified when this skill was written, so if no matching service appears, say so and point the user to the linked official page instead of guessing.
4. Draft the complaint first in plain words: who, what, where, since when, what relief is wanted. Show it to the user and ask for edits.
5. Enter the approved text into the form. Keep the user's own words for names and places.
6. After submission, note the grievance number the portal shows and tell the user to save it. To track, enter that number.
7. The 181 helpline is named in the catalogue; confirm the number and hours on the linked page before telling the user.
8. If a captcha or OTP appears, stop and ask the user to enter it. Do not read or solve it.
9. If the portal is down, times out or looks different from these steps, say so, give the linked page, and suggest trying later or asking at the nearest Sewa Kendra or the concerned office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, passwords, OTPs or captcha text in memory or files.
Show only the last four digits back to the user.

## Reply

Answer in the user's language, in Punjabi, Hindi or English.
Give the complaint number and status first, then what happens next. If drafting, show the full draft.

## Sources

https://connect.punjab.gov.in
https://edistrict.punjab.gov.in
