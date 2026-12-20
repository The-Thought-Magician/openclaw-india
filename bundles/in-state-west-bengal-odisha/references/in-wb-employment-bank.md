---
name: in-wb-employment-bank
description: Register on the West Bengal Employment Bank, renew the card and find state job notices (employment exchange, Employment Bank, rojgar, card renew).
homepage: https://employmentbankwb.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "💼",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "state-west-bengal-odisha",
      "access": "browser_login",
      "languages": [
        "bn",
        "hi",
        "en"
      ],
      "users": [
        "jobseekers",
        "students"
      ],
      "evidence": "https://employmentbankwb.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Employment Bank registration and renewal

## When to use

- "employment bank card renew korbo kibhabe"
- "Employment Bank me registration kaise karein?"
- "Any state job notice for me on the Employment Bank?"

## What you need

Education level, the user's registration number for renewal, and the user's own login.

## Steps

1. Open https://employmentbankwb.gov.in. If the site does not load or times out, do not retry in a loop; tell the user the portal is down and to try later.
2. For a new registration, read the page's instructions and document list; list them for the user.
3. Ask the user to sign in or register with their own details and OTP. Do not enter their credentials.
4. For renewal, open the renewal or card section, enter the registration number the user gave and read the due date and steps.
5. For job notices, read the notice list and tell the user those that match their education.
6. Do not promise a job or a card date.
7. If a captcha appears, ask the user to read it from the screen and type it in chat; never try to solve it yourself.
8. If the page layout has changed and a field or link is missing, stop, describe what you see, and point the user to the official page in Sources.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Show registration and Aadhaar numbers back only as the last four digits.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or what is missing), then the next action. Say that portal details can change and that the official page is the final word.

## Sources

https://employmentbankwb.gov.in
