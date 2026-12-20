---
name: in-wb-labour-welfare
description: Help an unorganised worker register for West Bengal social security (Samajik Suraksha Yojana) and check benefits (majur card, labour card, workers).
homepage: https://wblabour.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "👷",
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
        "gig workers",
        "workers"
      ],
      "evidence": "https://wblabour.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Unorganised worker registration

## When to use

- "majur card kibhabe banabo?"
- "WB labour card ke liye registration kaise karein?"
- "Which benefits does a registered worker get?"

## What you need

The worker's trade, age and whether they already have a registration number. The user signs in themselves.

## Steps

1. Open https://wblabour.gov.in. If the site does not load or times out, do not retry in a loop; tell the user the portal is down and to try later.
2. Find the registration page for unorganised workers. Read the eligibility and document list shown and list them for the user.
3. Ask the user to send photos of their documents; check them against the list.
4. For registration, ask the user to sign in or register with their own OTP; fill only what they gave.
5. For benefits, read the benefits listed on the page; do not state amounts that are not shown.
6. If the user is asked to pay an agent, advise them to use only the official page or the labour office.
7. If a captcha appears, ask the user to read it from the screen and type it in chat; never try to solve it yourself.
8. If the page layout has changed and a field or link is missing, stop, describe what you see, and point the user to the official page in Sources.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Show Aadhaar and bank numbers back only as the last four digits.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or what is missing), then the next action. Say that portal details can change and that the official page is the final word.

## Sources

https://wblabour.gov.in
