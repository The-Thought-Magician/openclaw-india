---
name: in-tg-edu-police-recruitment
description: Track TGPRB or AP SLPRB police constable and SI notifications, PET dates and results (constable notification, SI results, police recruitment)
homepage: https://slprb.ap.gov.in
metadata:
  {
    "openclaw": { "emoji": "👮", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["job seekers", "students"],
        "evidence": "https://www.tgprb.in",
        "checked": "2026-12-19",
      },
  }
---

# Police constable and SI recruitment tracker

## When to use

- "Constable notification eppudu"
- "SI results"
- "Police bharti ka naya notification batao"

## What you need

The state (Telangana or Andhra Pradesh) and the post (constable, SI), plus the candidate's application ID if asking for a result or hall ticket.
The user's own login for personal results.

## Steps

1. Telangana - open https://www.tgprb.in. Andhra Pradesh - open https://slprb.ap.gov.in. Both are public pages with no API.
2. Find the latest notice for the post and read the dates (application, PET or PMT, written test) and eligibility as shown.
3. For a personal result or hall ticket, use the candidate login option on the board's page; ask the user to type any captcha or OTP.
4. If the user sends a notice, read and summarise it.
5. Offer a reminder before the next date; create it only after the user says yes.
6. If the page is down, times out or no longer matches these steps, say so, do not guess a result, and give the official link to try again later. If a captcha or OTP appears, ask the user to type it or send it in chat for this one use.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the application ID or ID numbers after the task.

## Reply

Reply in the user's language, short, with the key fact first, then the next action.
Next date and what to do first, then eligibility and result status.

## Sources

https://www.tgprb.in
https://slprb.ap.gov.in
