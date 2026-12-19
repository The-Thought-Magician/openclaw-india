---
name: in-tg-gov-jobs-employment
description: Find state job melas, TASK and APSSDC training from official pages (job mela Hyderabad, TASK, APSSDC, skill training)
homepage: https://task.telangana.gov.in
metadata:
  {
    "openclaw": { "emoji": "💼", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["job seekers", "students"],
        "evidence": "https://apssdc.in",
        "checked": "2026-12-19",
      },
  }
---

# Job mela and training alerts

## When to use

- "Job mela Hyderabad"
- "APSSDC training kavali"
- "Naukri mela kab hai?"

## What you need

The city or district, the user's qualification and the field they want.

## Steps

1. Telangana - open https://task.telangana.gov.in. Andhra Pradesh - open https://apssdc.in. These are page reads; there is no API.
2. Find job mela or training announcements, and read date, venue, eligibility and how to register as shown.
3. Filter by the user's city and qualification; list only what matches.
4. Offer a reminder for the event date; create it only after the user says yes.
5. If the page is down, times out or no longer matches these steps, say so, do not guess a result, and give the official link to try again later. If a captcha or OTP appears, ask the user to type it or send it in chat for this one use.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's qualification or phone number after the task.

## Reply

Reply in the user's language, short, with the key fact first, then the next action.
Event, date and venue first, then how to register.

## Sources

https://task.telangana.gov.in
https://apssdc.in
