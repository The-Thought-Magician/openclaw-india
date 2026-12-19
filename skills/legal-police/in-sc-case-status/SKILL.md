---
name: in-sc-case-status
description: Check Supreme Court case status by diary number and see its listing (SC case status, diary number, SLP, supreme court).
homepage: https://www.sci.gov.in/case-status-diary-no/
metadata:
  {
    "openclaw": { "emoji": "🏛️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "legal-police",
        "access": "browser_login",
        "languages": ["en", "hi"],
        "users": ["lawyers", "litigants"],
        "evidence": "https://www.sci.gov.in/case-status-diary-no/",
        "checked": "2026-12-19",
      },
  }
---

# Supreme Court case status

## When to use

- "SC mein meri SLP ka status"
- "Check Supreme Court case status for diary number 1234/2024"

## What you need

The diary number and year, or case number, type and year. Ask for them if missing. Read them from a document the user sends.

## Steps

1. Open https://www.sci.gov.in/case-status-diary-no/ in the OpenClaw browser.
2. Enter the diary number and year in the fields. A captcha appears; ask the user to type it or send it in chat.
3. Read the case details, status (pending or disposed), next listing date and the last order.
4. If the page is down or has changed, say so, and ask the user to check the same link later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Keep case details only for this task and do not save them to memory or files.

## Reply

Reply in the user's language, short, with the key fact first, then the next action.
First line: pending or disposed and the next date. Then the party names and the last order in one line.

## Sources

https://www.sci.gov.in/case-status-diary-no/
