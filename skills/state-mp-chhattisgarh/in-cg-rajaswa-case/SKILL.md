---
name: in-cg-rajaswa-case
description: Check a Chhattisgarh revenue court (tehsil, SDM) case status on the state revenue portal (rajaswa case, tehsil court case status, revenue case CG)
homepage: https://revenue.cg.nic.in/
metadata:
  {
    "openclaw": { "emoji": "⚖️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["farmers"],
        "evidence": "https://informatics.nic.in/files/websites/october-2025/chhattisgarh.php",
        "checked": "2026-12-19",
      },
  }
---

# Chhattisgarh revenue court case status

## When to use

- "tehsil court case status"
- "mere rajaswa case ki agli tarikh kya hai"
- "Check my revenue court case in Chhattisgarh"

## What you need

District, tehsil, court name and the case number or party name, as the portal asks.

## Steps

1. Open https://revenue.cg.nic.in/ in the OpenClaw browser and find the case lookup or case status option.
2. Select district, tehsil and court, then enter the case number or party name as the user gave it.
3. Read the case stage, the next hearing date, the court and the order status shown.
4. If no case is found, ask the user to re-check the case number, year and court name; do not guess.
5. Explain only what the page shows. For legal advice, tell the user to ask the court office or a lawyer.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser or send it in chat for this one use; never guess it.
7. If the page is down, slow or looks different from these steps, do not retry in a loop: tell the user, give the link, and suggest trying later or checking the linked official page.
8. Never invent a fee, deadline or helpline number; if the page does not show it, say to check the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or login details, in memory or files; show only the last four digits back.
Keep only what the user agrees to for a reminder.

## Reply

Answer in the user's language, short.
First line: the key fact (status, amount, date or result), then the next action.
Say when the answer comes from a page you could not open or read.

## Sources

https://revenue.cg.nic.in/
https://informatics.nic.in/files/websites/october-2025/chhattisgarh.php
