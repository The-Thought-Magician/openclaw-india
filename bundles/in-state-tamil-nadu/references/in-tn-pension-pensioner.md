---
name: in-tn-pension-pensioner
description: Help Tamil Nadu pensioners with pension slip and treasury queries on Karuvoolam (pension slip, pensioner, treasury, TN pension).
homepage: https://www.karuvoolam.tn.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "👴",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "state-tamil-nadu",
      "access": "browser_login",
      "languages": [
        "ta",
        "en"
      ],
      "users": [
        "pensioners"
      ],
      "evidence": "https://www.karuvoolam.tn.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Government pensioner services

## When to use

- "Pension slip"
- "ஓய்வூதிய சீட்டு பார்க்க வேண்டும்"
- "Meri pension slip dikhao"

## What you need

The pensioner's own login on the portal and the month wanted. Ask for what is missing.

## Steps

1. Open https://www.karuvoolam.tn.gov.in in the OpenClaw browser.
2. Ask the user to log in themselves; do not ask for the password in chat.
3. Find the pensioner section and the pension slip. Read the month, gross pension, deductions and net amount.
4. For other queries, read the options on the page and say which fits. Never guess a treasury office address or number; use the page.
5. If the site is down, shows an error page or a 502/503, stop, say the portal is unavailable, and ask the user to try later; do not retry in a loop.
6. If a captcha or OTP appears, ask the user to type it in the browser themselves; never guess it or bypass it.
7. If the page looks different from these steps or the menu item is missing, say so and point the user to the official page in Sources instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep passwords, OTPs or login details after the task.

## Reply

Net pension and month first, then deductions.
Reply in the user's language, short, with the key fact first.

## Sources

https://www.karuvoolam.tn.gov.in
