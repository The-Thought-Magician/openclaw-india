---
name: in-upmsp-result
description: Fetch the UP Board class 10 or 12 result by roll number from the UPMSP results page (UP board result, roll number, high school, intermediate).
homepage: https://results.upmsp.edu.in/
metadata:
  {
    "openclaw": { "emoji": "📊", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["jobseekers", "parents", "students"],
        "evidence": "https://upmsp.edu.in/",
        "checked": "2026-12-19",
      },
  }
---

# UP Board result lookup

## When to use

- "UP board result dekho"
- "यूपी बोर्ड 12वीं का रिजल्ट देखना है"
- "Check my class 10 UP Board result"

## What you need

The class (10 or 12), the exam year and the roll number. Ask for each if missing.

## Steps

1. Open https://results.upmsp.edu.in/. It is a public roll-number form with no API, and it returned 403 to the checker, so it may block or fail.
2. Choose the class and year. Enter the roll number exactly as the user gave it.
3. If a captcha appears, ask the user to type it; never solve it yourself.
4. Read the name, marks per subject, total, result (pass, fail or other) and division.
5. If a mark looks wrong, tell the user to contact the school or board about re-evaluation or correction; read the process from the board site, not from memory.
6. If the site is down or looks different from these steps, say so, do not guess, and give the linked page so the user can retry later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the roll number or marks after the task. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in simple Hindi or the user's language. First line: pass or fail, and total with division. Then subject marks.

## Sources

https://results.upmsp.edu.in/
https://upmsp.edu.in/
