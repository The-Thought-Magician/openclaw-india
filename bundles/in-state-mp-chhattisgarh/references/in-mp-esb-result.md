---
name: in-mp-esb-result
description: Fetch MP ESB admit card, result and answer key from the portal after the user logs in (MPESB admit card, result, answer key, MP exam)
homepage: https://esb.mp.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🎓", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["jobseekers"],
        "evidence": "https://scroll.in/announcements/1085286/mpesb-results-2025-declared-for-group-1-2-exams-heres-download-link",
        "checked": "2026-12-19",
      },
  }
---

# MP ESB admit card, result and answer key

## When to use

- "ESB admit card kab aayega"
- "MP ESB result dekho"
- "Download my MPESB answer key"

## What you need

The exam name and the user's application number and date of birth (or password). Ask the user to type any password themselves; do not request it in chat.

## Steps

1. Open https://esb.mp.gov.in/ in the OpenClaw browser. If the page shows a maintenance note or does not load, tell the user, do not guess, and suggest trying later or checking the linked official page.
2. Find the admit card, result or answer key link for the named exam on the home page. If the exam is not listed, say it is not published yet and read the latest notice for any announced date.
3. Enter the application number and date of birth the user gave. Leave the password field for the user to type.
4. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
5. Read the roll number, exam date, time and centre from the admit card, or the marks and status from the result. Download the PDF only after the user says yes, and tell the user where it was saved.
6. If the page layout has changed and you cannot find the item, describe what you see and point the user to the linked official page; do not click unrelated buttons.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language (Hindi or English).
Give roll number, exam date and centre, or the result status, then the next step.

## Sources

https://esb.mp.gov.in/
https://scroll.in/announcements/1085286/mpesb-results-2025-declared-for-group-1-2-exams-heres-download-link
