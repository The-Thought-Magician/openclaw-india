---
name: in-rte-lottery-status
description: Check your RTE 25% quota lottery result, allotted school and reporting date on the state portal (RTE lottery, allotment, 25 percent quota)
metadata:
  {
    "openclaw": { "emoji": "🎲", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "school-education",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["parents"],
        "evidence": "https://news.careers360.com/up-rte-admission-2026-27-private-schools-25-percent-quota-online-application-lottery-system-nursery-lkg-ukg-class1-eligibility",
        "checked": "2026-12-19",
      },
  }
---

# RTE lottery/allotment status

## When to use

- "RTE lottery mein number aaya?"
- "Check my child's RTE allotment and which school we got"
- "RTE school ka reporting date kab hai?"

## What you need

The state, the application number and the child's date of birth.
The user's own login on the state RTE portal if the portal asks for one.
Each state runs its own RTE portal; if the user does not know it, ask the state and say you will use that state's official education department site.

## Steps

1. Ask the state and the application number. Do not guess the portal address; open the state RTE portal the user names, or search for the state's official education department RTE page and confirm it ends in gov.in or nic.in.
2. Open the status or lottery result page in the OpenClaw browser. Enter the application number and the child's date of birth as the page asks.
3. If there is a captcha or OTP, stop and ask the user to type it. Do not try to read or solve it.
4. Read: result (selected, waitlisted, not selected), allotted school name and address, reporting date, documents to carry, and any verification step by the DEO or BEO.
5. If the portal is down, the result is not yet published, or the page looks different, say so and give the portal link to retry later. UP applications ran in phases in 2026, so the result date can differ by phase; check the portal for the date.
6. If selected, list the documents the portal names and the reporting date. If waitlisted or rejected, offer `in-rte-rejection-appeal`.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language. First line: selected, waitlisted or not selected. Then school name, reporting date and documents. End with the next action.

## Sources

https://news.careers360.com/up-rte-admission-2026-27-private-schools-25-percent-quota-online-application-lottery-system-nursery-lkg-ukg-class1-eligibility
State RTE portal named by the user
