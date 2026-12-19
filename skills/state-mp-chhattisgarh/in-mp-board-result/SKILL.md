---
name: in-mp-board-result
description: Check an MPBSE class 10 or 12 result by roll number on the MP Board site (MP board result, 10th ka result, 12th result, MPBSE)
homepage: https://mpbse.nic.in/
metadata:
  {
    "openclaw": { "emoji": "📊", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["parents", "students"],
        "evidence": "https://mpbse.nic.in/",
        "checked": "2026-12-19",
      },
  }
---

# MP Board result by roll number

## When to use

- "MP board result"
- "10th ka result dekho roll number se"
- "What is my MP Board class 12 result?"

## What you need

Class (10 or 12), exam year and roll number. Ask the user to type the roll number.

## Steps

1. Open https://mpbse.nic.in/ in the OpenClaw browser and find the result link for the right class and year.
2. Enter the roll number as the user gave it; the user types any captcha.
3. Read the student name, subject marks, total and the result status shown.
4. If the result link is not live yet, say so and give the page; do not guess a date.
5. Tell the user to check the marksheet from the school for any difference.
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

https://mpbse.nic.in/
