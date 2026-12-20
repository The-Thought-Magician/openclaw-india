---
name: in-cg-psc
description: Find Chhattisgarh PSC notifications, exam dates, admit cards and results on the CGPSC site (CGPSC mains date, CG PSC result, CGPSC notification)
homepage: https://psc.cg.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📝", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["students"],
        "evidence": "https://vyapam.cgstate.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# CGPSC exam alerts and dates

## When to use

- "CGPSC mains date"
- "CG PSC ka naya notification aaya kya?"
- "Is the CGPSC result out?"

## What you need

The exam name and year (for example the State Service Exam). Roll number only if the user wants a result or admit card.

## Steps

1. Open https://psc.cg.gov.in/ in the OpenClaw browser and look at the latest notices, advertisements and results sections.
2. Find the notice for the exam the user named. Read the title, the date it was issued, and any dates it gives for application, admit card, exam and result.
3. Report only dates written in the notice. If the notice says dates will be announced later, say that.
4. For a result or admit card, ask the user to type their roll number and captcha themselves if the page requires them.
5. Always name the notice title and date so the user can check it.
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

https://psc.cg.gov.in/
https://vyapam.cgstate.gov.in/
