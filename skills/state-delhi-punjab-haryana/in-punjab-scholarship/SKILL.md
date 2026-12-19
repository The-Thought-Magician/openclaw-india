---
name: in-punjab-scholarship
description: Match a student to the Punjab post-matric scholarship for SC and OBC and track its status on Connect Punjab (post matric scholarship, SC, OBC).
homepage: https://edistrict.punjab.gov.in
metadata:
  {
    "openclaw": { "emoji": "🎓", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["pa", "hi", "en"],
        "users": ["students"],
        "evidence": "https://connect.punjab.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Punjab post-matric scholarship (SC/OBC)

## When to use

- "post matric scholarship Punjab"
- "Meri scholarship di status dasso"
- "Which scholarship can I apply for after class 12 in Punjab?"

## What you need

The student's course, category, family income and institution. The student signs in with their own login.

## Steps

1. Ask the user to open the OpenClaw browser and sign in themselves at https://connect.punjab.gov.in (also try https://edistrict.punjab.gov.in). Never ask for their password.
2. If the page looks blank, wait for it to load: these portals draw their menus with JavaScript.
3. Look in the service list for the post-matric scholarship service for SC or OBC students. The service list was not verified when this skill was written, so if no matching service appears, say so and point the user to the linked official page instead of guessing.
4. Read eligibility, documents and the last date from the page. Do not state them from memory.
5. To track, ask for the application ID and read the status shown.
6. If a captcha or OTP appears, stop and ask the user to enter it. Do not read or solve it.
7. If the portal is down, times out or looks different from these steps, say so, give the linked page, and suggest trying later or asking at the nearest Sewa Kendra or the concerned office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, passwords, OTPs or captcha text in memory or files.
Show only the last four digits back to the user.

## Reply

Answer in the user's language, in Punjabi, Hindi or English.
Give eligibility or status first, then the document or date to act on.

## Sources

https://connect.punjab.gov.in
https://edistrict.punjab.gov.in
