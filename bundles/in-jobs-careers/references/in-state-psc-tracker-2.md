---
name: in-state-psc-tracker-2
description: Track state PSC notices (UPPSC, BPSC, MPSC, TNPSC, KPSC, RPSC, WBPSC) in the user's state and language (PSC vacancy, notification).
homepage: https://uppsc.up.nic.in/
metadata:
  {
    "openclaw": { "emoji": "🏛️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "jobs-careers",
        "access": "browser_login",
        "languages": ["hi", "ta", "mr", "bn", "te", "kn"],
        "users": ["rural-youth", "students"],
        "evidence": "https://upsc.gov.in/examinations/active-examinations",
        "checked": "2026-12-19",
      },
  }
---

# State PSC notification tracker

## When to use

- "BPSC ki nayi vacancy"
- "TNPSC group 4 notification eppo?"
- "UPPSC ka naya notice dikhao"

## What you need

The user's state and the exam, for example Group 4 or PCS. Ask if missing.

## Steps

1. Open the state PSC site in the browser: https://www.tnpsc.gov.in/ , https://www.bpsc.bih.nic.in/ or https://uppsc.up.nic.in/ . For other states ask the user for the commission's official site; there is no common API.
2. Find the notices or advertisement page. Read post names, vacancies, apply window, exam date and the notice PDF.
3. Give the facts as printed. If the page is in the state language, reply in the user's language.
4. If a date is not yet out, say 'not announced'.
5. Remind the user to confirm on the commission site before paying a fee. If a captcha or OTP appears, ask the user to type it themselves or send it in chat for this one use. If the page is down, shows an error or looks different from this description, say so, do not guess, and send the user to the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep roll numbers, phone numbers, Aadhaar, PAN or bank details after the answer. Show only the last four digits of any ID back.

## Reply

Answer in the user's language.
First line: the key fact (date, status or answer).
Then the next action and the official link to check.

## Sources

https://www.tnpsc.gov.in/
https://www.bpsc.bih.nic.in/
https://uppsc.up.nic.in/
https://upsc.gov.in/examinations/active-examinations
