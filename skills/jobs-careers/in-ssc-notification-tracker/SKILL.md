---
name: in-ssc-notification-tracker
description: Give dates for SSC CGL, CHSL, MTS and GD notices, apply window, exam and result (SSC calendar, SSC CGL form, SSC GD, last date).
homepage: https://ssc.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📅", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "jobs-careers",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["students"],
        "evidence": "https://www.adda247.com/exams/ssc/ssc-received-28-lakh-applications-for-cgl-posts-against-14582-vacancies/",
        "checked": "2026-12-19",
      },
  }
---

# SSC exam calendar and notification tracker

## When to use

- "SSC CGL ka form kab aayega?"
- "When is SSC CHSL tier 1?"
- "SSC GD ki last date kya hai"

## What you need

Which SSC exam (CGL, CHSL, MTS, GD) and the year. Ask if missing.

## Steps

1. Open https://ssc.gov.in/ in the browser and find the notices and the exam calendar pages. There is no API; pages are HTML and PDF.
2. Read the calendar entry for the exam: notice date, apply window, fee last date, correction window, exam month and result if printed.
3. Open the latest notice PDF for details when asked: posts, age and qualification.
4. Give dates as printed. If no date is announced say 'not announced' and never guess.
5. Remind the user that the calendar can change and to check the notice. Offer a reminder before the last date. If a captcha or OTP appears, ask the user to type it themselves or send it in chat for this one use. If the page is down, shows an error or looks different from this description, say so, do not guess, and send the user to the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep roll numbers, phone numbers, Aadhaar, PAN or bank details after the answer. Show only the last four digits of any ID back.

## Reply

Answer in the user's language.
First line: the key fact (date, status or answer).
Then the next action and the official link to check.

## Sources

https://ssc.gov.in/
https://www.adda247.com/exams/ssc/ssc-received-28-lakh-applications-for-cgl-posts-against-14582-vacancies/
