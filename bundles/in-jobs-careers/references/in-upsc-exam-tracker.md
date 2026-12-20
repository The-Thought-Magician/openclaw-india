---
name: in-upsc-exam-tracker
description: Track UPSC CSE, CDS, NDA, CAPF and ESE notices, apply dates and admit cards (UPSC, civil services, NDA, CDS, prelims date).
homepage: https://upsc.gov.in/examinations/active-examinations
metadata:
  {
    "openclaw": { "emoji": "🏅", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "jobs-careers",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["aspirants", "students"],
        "evidence": "https://upsc.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# UPSC exam calendar and notice tracker

## When to use

- "UPSC prelims 2027 kab hai?"
- "NDA application last date"
- "Is the CDS admit card out?"

## What you need

Which UPSC exam and the year. Ask if missing.

## Steps

1. Open https://upsc.gov.in/examinations/active-examinations in the browser. Pages are HTML and PDF; there is no API.
2. Find the exam in the active list. Read the notice date, apply window, exam date and admit card or result notice as printed.
3. Open the notice PDF when the user asks about age, attempts or qualification and quote it.
4. If a date is not yet announced, say so; do not use dates from news or memory. Link https://upsc.gov.in/ for the exam calendar.
5. Offer a reminder before the last date. If a captcha or OTP appears, ask the user to type it themselves or send it in chat for this one use. If the page is down, shows an error or looks different from this description, say so, do not guess, and send the user to the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep roll numbers, phone numbers, Aadhaar, PAN or bank details after the answer. Show only the last four digits of any ID back.

## Reply

Answer in the user's language.
First line: the key fact (date, status or answer).
Then the next action and the official link to check.

## Sources

https://upsc.gov.in/examinations/active-examinations
https://upsc.gov.in/
