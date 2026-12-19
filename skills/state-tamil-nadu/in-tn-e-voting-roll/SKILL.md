---
name: in-tn-e-voting-roll
description: Search the voter list, correct entries and find the polling booth for Tamil Nadu voters (voter list, EPIC, Form 6, Form 8, SIR).
homepage: https://voters.eci.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🗳️",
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
        "voters"
      ],
      "evidence": "https://elections.tn.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Voter list and SIR

## When to use

- "Voter list la peyar iruka?"
- "வாக்காளர் பட்டியலில் என் பெயர் உள்ளதா?"
- "Voter list mein mera naam hai ya nahi"

## What you need

The voter ID (EPIC) number or name, age or date of birth, and constituency. Ask for what is missing.

## Steps

1. Open https://voters.eci.gov.in (national portal) in the OpenClaw browser and use the search the roll option with the EPIC number or the details given.
2. Read the name, part number and polling station shown.
3. For a correction, Form 8 is the usual form, and for a new name, Form 6; tell the user to confirm on the portal, and ask them to log in themselves.
4. For state notices, check https://elections.tn.gov.in.
5. If the site is down, shows an error page or a 502/503, stop, say the portal is unavailable, and ask the user to try later; do not retry in a loop.
6. If a captcha or OTP appears, ask the user to type it in the browser themselves; never guess it or bypass it.
7. If the page looks different from these steps or the menu item is missing, say so and point the user to the official page in Sources instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep passwords, OTPs or login details after the task.

## Reply

Found or not found first, then the booth or the form needed.
Reply in the user's language, short, with the key fact first.

## Sources

https://voters.eci.gov.in
https://elections.tn.gov.in
