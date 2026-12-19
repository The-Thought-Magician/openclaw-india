---
name: in-mp-bill-pay
description: Fetch an MP electricity bill amount from the consumer number on the discom quick pay page (bijli bill kitna baki, MPCZ quick pay, consumer number)
homepage: https://mpez.co.in/
metadata:
  {
    "openclaw": { "emoji": "💡", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["households"],
        "evidence": "https://mpcz.co.in/",
        "checked": "2026-12-19",
      },
  }
---

# MP electricity bill amount check

## When to use

- "bijli bill kitna baki hai"
- "mera MP bijli bill ka amount batao"
- "What is my electricity due in Madhya Pradesh?"

## What you need

The consumer number and the company (MPCZ, MPEZ or MPWZ). Ask for what is missing.

## Steps

1. Open https://mpcz.co.in/ (or https://mpez.co.in/ or https://mpwz.co.in/ for the other regions) in the OpenClaw browser and find quick pay or bill view.
2. Enter the consumer number as the user gave it.
3. Read the consumer name, bill month, amount due and due date.
4. Tell the user the payment, if wanted, is done on the official page by the user; never enter payment details.
5. If the number is not found, ask the user to re-check it against the printed bill or try the right region.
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

https://mpcz.co.in/
https://mpez.co.in/
https://mpwz.co.in/
