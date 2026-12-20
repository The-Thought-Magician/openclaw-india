---
name: in-mgnrega-job-card
description: Check MGNREGA job card, work demand, muster roll and wage payment status on the public NREGA reports (NREGA mazdoori, job card list, wage status).
homepage: https://nrega.nic.in/
metadata:
  {
    "openclaw": { "emoji": "🏗️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "jobs-careers",
        "access": "browser_login",
        "languages": ["hi", "te", "ta", "or", "bn"],
        "users": ["workers", "rural"],
        "evidence": "https://nrega.nic.in/",
        "checked": "2026-12-19",
      },
  }
---

# MGNREGA job card and wage status

## When to use

- "NREGA ki mazdoori kab aayegi"
- "job card list me naam"
- "Check my MGNREGA wage payment status"
- The user sends a related document, photo or message.

## What you need

The state, district, block and gram panchayat, and the job card number or the worker's name.
Ask for any that are missing.

## Steps

1. Open https://nrega.nic.in/ in the OpenClaw browser and go to the public reports section.
2. Pick the financial year, then the state, district, block and panchayat. Open the job card or muster roll or payment report for it.
3. Find the user's name or job card number and read the work, days worked, wage amount and payment status.
4. If the wage shows paid, tell the user to check the bank passbook; if pending, note the date and tell the user to ask the Gram Rozgar Sevak or the block office.
5. If the name is not in the list, tell the user to ask the gram panchayat; use `in-mgnrega-work-demand` to draft a request for work.
6. If a captcha or OTP appears, stop and ask the user to solve or type it themselves. If the page is down or has changed, say so, give the link and ask the user to try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep job card numbers in full or bank account numbers; show only the last four digits.

## Reply

Reply in the user's language. First line: the status (paid, pending, not found) with the date. Then the next action.

## Sources

https://nrega.nic.in/
