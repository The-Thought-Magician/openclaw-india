---
name: in-punjab-psssb
description: Find PPSC and PSSSB recruitment notices, admit cards and results from official pages (PPSC, PSSSB, Punjab govt job, exam date, admit card).
homepage: https://sssb.punjab.gov.in
metadata:
  {
    "openclaw": { "emoji": "📝" },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "document",
        "languages": ["pa", "hi", "en"],
        "users": ["job-seekers"],
        "evidence": "https://www.ppsc.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# PPSC/PSSSB exam alerts

## When to use

- "PPSC exam date"
- "Punjab sarkari naukri di notification dasso"
- "Is there a PSSSB admit card out?"

## What you need

The post or exam name, and the advertisement number if known. A PDF notice from the user can be read directly.

## Steps

1. Open https://www.ppsc.gov.in with web_fetch and look for the notices, admit card and results links. Read the title, date and advertisement number.
2. The PSSSB site https://sssb.punjab.gov.in did not respond when this skill was written. Try it, and if it fails say so and ask the user to check later.
3. If the user sends a notice PDF, read the post, vacancies, eligibility, dates and how to apply, and explain them.
4. Give dates exactly as the notice states them. Say the notice is the final authority.
5. Offer a reminder before the last date only after the user says yes.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, passwords, OTPs or captcha text in memory or files.
Show only the last four digits back to the user.

## Reply

Answer in the user's language, in Punjabi, Hindi or English.
Give the exam or last date first, then eligibility in one line and the link to apply.

## Sources

https://www.ppsc.gov.in
https://sssb.punjab.gov.in
