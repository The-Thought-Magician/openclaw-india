---
name: in-sub-div-survey
description: Track a land survey or subdivision (patta) application status on the Tamil Nadu revenue portal (survey, subdivision, patta chitta, TamilNilam).
homepage: https://tamilnilam.tn.gov.in/Revenue/
metadata:
  {
    "openclaw": {
      "emoji": "🗺️",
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
        "landowners"
      ],
      "evidence": "https://tamilnilam.tn.gov.in/Revenue/",
      "checked": "2026-12-19"
    }
  }
---

# Land survey / subdivision status

## When to use

- "Land survey application status"
- "பட்டா உட்பிரிவு மனு நிலை என்ன?"
- "Zameen ka survey application ka status batao"

## What you need

The application number, the district and taluk, and the user's own login if needed. Ask for what is missing.

## Steps

1. Open https://tamilnilam.tn.gov.in/Revenue/ in the OpenClaw browser.
2. Find the application status option and enter the application number. Ask the user to log in themselves if the page asks.
3. Read the status, the date and any remark such as inspection or objection.
4. If no status service is found, say so and ask the user to contact the taluk office.
5. If the site is down, shows an error page or a 502/503, stop, say the portal is unavailable, and ask the user to try later; do not retry in a loop.
6. If a captcha or OTP appears, ask the user to type it in the browser themselves; never guess it or bypass it.
7. If the page looks different from these steps or the menu item is missing, say so and point the user to the official page in Sources instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep passwords, OTPs or login details after the task.

## Reply

Status and date first, then the next action.
Reply in the user's language, short, with the key fact first.

## Sources

https://tamilnilam.tn.gov.in/Revenue/
