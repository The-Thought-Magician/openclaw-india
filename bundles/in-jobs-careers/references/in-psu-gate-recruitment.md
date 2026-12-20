---
name: in-psu-gate-recruitment
description: Track PSU recruitment via GATE and direct hiring at ONGC, NTPC and IOCL (PSU job, GATE, ONGC, NTPC, IOCL).
homepage: https://www.ntpc.co.in/
metadata:
  {
    "openclaw": { "emoji": "🏭", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "jobs-careers",
        "access": "browser_login",
        "languages": ["en", "hi"],
        "users": ["engineering-students"],
        "evidence": "https://upsc.gov.in/examinations/active-examinations",
        "checked": "2026-12-19",
      },
  }
---

# PSU and GATE-based recruitment tracker

## When to use

- "GATE se PSU job notifications"
- "NTPC engineer recruitment kab aayegi?"
- "Which PSUs hire through GATE?"

## What you need

The user's engineering branch, GATE year and score if any, and the PSUs they care about.

## Steps

1. Open the PSU's careers page in the browser, for example https://www.ntpc.co.in/ and https://ongcindia.com/. Find the recruitment or careers link. There is no API.
2. Read each open notice: post, discipline, whether GATE is used, apply window, and the PDF notice.
3. Match the user's branch with the notices. List the ones that fit with the last date as printed.
4. Tell the user which PSU pages you could not open. For a PSU not linked here, ask the user for its official site.
5. Say that dates and cut-offs must be confirmed on the PSU's notice. If a captcha or OTP appears, ask the user to type it themselves or send it in chat for this one use. If the page is down, shows an error or looks different from this description, say so, do not guess, and send the user to the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep roll numbers, phone numbers, Aadhaar, PAN or bank details after the answer. Show only the last four digits of any ID back.

## Reply

Answer in the user's language.
First line: the key fact (date, status or answer).
Then the next action and the official link to check.

## Sources

https://www.ntpc.co.in/
https://ongcindia.com/
https://upsc.gov.in/examinations/active-examinations
