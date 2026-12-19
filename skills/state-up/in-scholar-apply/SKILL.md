---
name: in-scholar-apply
description: Guide the UP post-matric scholarship form (SC/ST/OBC/General) and documents on scholarship.up.gov.in (scholarship form, chhatravritti, UP scholarship).
homepage: https://scholarship.up.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🎓", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["elders", "parents", "rural", "students"],
        "evidence": "https://negd.gov.in/isl/Directory/statedata/163",
        "checked": "2026-12-19",
      },
  }
---

# Post-matric scholarship application

## When to use

- "scholarship form bharna hai"
- "scholarship ka paisa nahi aaya"
- "छात्रवृत्ति फॉर्म कैसे भरें?"

## What you need

The student's course, class, category and income certificate details. The user logs in with the student's own registration; ask for it.

## Steps

1. Open https://scholarship.up.gov.in/. The portal was not reachable from the checker, so it may be slow or down; If the site is down or looks different from these steps, say so, do not guess, and give the linked page so the user can retry later.
2. Find the student login or new registration. The user types the password and any OTP.
3. Pick the scheme that matches the student's category and course. Read the document list on the page and tell the user which to upload; do not invent a list.
4. Fill the fields from what the user gave. Show the full form and follow the Approval section before final submission.
5. If a captcha appears, ask the user to type it; never solve it yourself.
6. After submitting, read out the registration or application number and the next step, which is usually verification by the college.
7. If the user says money has not come, use the `in-scholar-status` skill.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep Aadhaar, bank account or income certificate numbers; show only the last four digits. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in simple Hindi or the user's language. First line: what was done or what is missing. Then the next step.

## Sources

https://scholarship.up.gov.in/
https://negd.gov.in/isl/Directory/statedata/163
