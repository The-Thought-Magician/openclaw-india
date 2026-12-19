---
name: in-tribunal-case-status
description: Check case status in NCLT, e-Jagriti consumer commissions and other tribunals (NCLT, consumer court, ITAT, case status).
homepage: https://nclt.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏛️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "legal-police",
        "access": "browser_login",
        "languages": ["en", "hi"],
        "users": ["businesses", "consumers"],
        "evidence": "https://e-jagriti.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Tribunal/NCLT/consumer commission status

## When to use

- "NCLT mein case status"
- "NCLT mein case status batao"
- "Check my consumer case status on e-Jagriti"

## What you need

Which tribunal or commission, and the case or filing number, year, and party name. Ask if missing.

## Steps

1. Ask which tribunal. For NCLT use https://nclt.gov.in ; for consumer commissions use https://e-jagriti.gov.in (a JavaScript app). Other tribunals have their own portals; ask the user for the official link.
2. Open the portal in the OpenClaw browser and go to case status. Enter the case number, year or party name as the page asks.
3. A captcha may appear; ask the user to type it. If a login is needed, the user logs in.
4. Read the status, the next hearing date, the bench and the last order.
5. If the page is down or has changed, tell the user and try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Keep case details only for this task and do not save them to memory or files.

## Reply

Reply in the user's language, short, with the key fact first, then the next action.
First line: status and the next hearing date. Then the bench and last order.

## Sources

https://nclt.gov.in
https://e-jagriti.gov.in
