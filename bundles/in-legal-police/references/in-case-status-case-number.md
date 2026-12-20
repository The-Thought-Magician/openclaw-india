---
name: in-case-status-case-number
description: Check an eCourts case status from case type, number and year (case status, case number, civil suit, hearing date, eCourts)
homepage: https://services.ecourts.gov.in/ecourtindia_v6/
metadata:
  {
    "openclaw": { "emoji": "🏛️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "legal-police",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["litigants"],
        "evidence": "https://www.drishtiias.com/daily-updates/daily-news-analysis/digital-transformation-of-indian-judiciary/print_manually",
        "checked": "2026-12-19",
      },
  }
---

# Case status by case number

## When to use

- "Civil suit 123/2021 ka status"
- "What is the status of case number 456/2020 in the district court?"
- "Mere case ka agli tareekh kya hai?"

## What you need

State, district, court complex, case type, case number and year. The user must be present to type the captcha. If the CNR is known, use `in-case-status-cnr` instead.

## Steps

1. Open the browser on the user's machine at https://services.ecourts.gov.in/ecourtindia_v6/ and choose Case Status, then Case Number.
2. Select state, district and court complex or establishment from the lists, then the case type, then type the case number and year.
3. If a captcha shows, ask the user to type it, or to send it in chat for this one use; never try to bypass it. Press the search button only after the user confirms the entered details.
4. Open the case result and read: case number, parties, filing date, stage, last and next hearing date, court and judge, and the order list if shown.
5. If no case is found, check the case type and year with the user, try the other court complex, or ask for the CNR.
6. If the portal is down or slow, say so, give the link and ask the user to try later. If the page layout has changed, describe what you see and ask the user to confirm before you go on.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Keep only what the user asks you to remember. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first, then the next action. Say plainly that this is an explanation of the official process, not legal advice, and point to a lawyer or the District Legal Services Authority for decisions.

## Sources

https://services.ecourts.gov.in/ecourtindia_v6/
