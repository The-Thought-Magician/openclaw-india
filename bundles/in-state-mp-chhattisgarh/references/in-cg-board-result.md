---
name: in-cg-board-result
description: Check a Chhattisgarh Board (CGBSE) Class 10 or 12 result by roll number (CG board result, CGBSE result, 10th 12th result, marksheet).
homepage: https://cgbse.nic.in/
metadata:
  {
    "openclaw": { "emoji": "🎓", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["students"],
        "evidence": "https://cgbse.nic.in/",
        "checked": "2026-12-19",
      },
  }
---

# CGBSE board result

## When to use

- "CG board result"
- "mera 12th ka result dekho"
- "CGBSE class 10 result roll number"

## What you need

Class (10 or 12), exam year and roll number. Ask for what is missing.

## Steps

1. Open https://cgbse.nic.in/ and find the result link for the class and year. No official API for individuals; use the browser.
2. Enter the roll number in the field shown and submit the lookup.
3. Read name, subject marks, total and result status. If a captcha shows, the user types it.
4. If results are not out or the site is busy, say so and suggest trying later on the same page.
5. If a captcha appears, ask the user to type it or send it in chat for this one use. If the page is down, shows an error or has changed from these steps, say so, do not guess, and point the user to the linked official page to try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or OTPs, in memory or files; show only the last four digits back.
Keep only what the user agrees to for reminders.

## Reply

Reply in the user's language, short: pass or fail and total first, then subject marks, then next steps the page lists.

## Sources

https://cgbse.nic.in/
