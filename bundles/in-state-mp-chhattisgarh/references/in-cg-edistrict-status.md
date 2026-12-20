---
name: in-cg-edistrict-status
description: Check the status of a Chhattisgarh e-District or Lok Seva application by application ID (aavedan status, e-District status, certificate status CG).
homepage: https://edistrict.cgstate.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🔎", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["rural"],
        "evidence": "https://www.indiafilings.com/learn/chhattisgarh-e-district-portal",
        "checked": "2026-12-19",
      },
  }
---

# CG application status

## When to use

- "mera aavedan kahan tak pahuncha"
- "Check my e-District application status"
- "praman patra ka status batao"

## What you need

The application ID or receipt number, and the applicant's mobile if asked. Ask for what is missing.

## Steps

1. Open https://edistrict.cgstate.gov.in/ and find the application status or track link. The site may redirect to a newer portal; follow the official redirect.
2. Enter the application ID in the field shown; the user types any captcha or OTP.
3. Read the current stage, date, officer or office and any remark.
4. If pending past the time the page states, tell the user to contact the office named on the page.
5. If a captcha appears, ask the user to type it or send it in chat for this one use. If the page is down, shows an error or has changed from these steps, say so, do not guess, and point the user to the linked official page to try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or OTPs, in memory or files; show only the last four digits back.
Keep only what the user agrees to for reminders.

## Reply

Reply in the user's language, short: current status first, then the date and any remark, then next action.

## Sources

https://edistrict.cgstate.gov.in/
https://www.indiafilings.com/learn/chhattisgarh-e-district-portal
