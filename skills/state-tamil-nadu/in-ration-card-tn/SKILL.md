---
name: in-ration-card-tn
description: Apply for, correct or track a Tamil Nadu smart ration card, and add or remove a member on TNPDS (ration card, kudumba attai, family card).
homepage: https://tnpds.gov.in/pages/home.xhtml
metadata:
  {
    "openclaw": {
      "emoji": "🍚",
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
        "families",
        "rural"
      ],
      "evidence": "https://tnpds.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Ration card services

## When to use

- "Ration card member add panna"
- "குடும்ப அட்டை திருத்தம் எப்படி?"
- "Ration card mein naam jodna hai"

## What you need

What the user wants: new card, correction, add or remove a member, or tracking. Also the registered mobile number (the OTP goes there) and any application number. Ask for what is missing.

## Steps

1. Open https://tnpds.gov.in/pages/home.xhtml in the OpenClaw browser.
2. The site uses mobile OTP login and has bot protection. Ask the user to enter the mobile number and the OTP themselves.
3. After login, find the service that matches the request (new card, correction, member add or remove, status). Read the form fields and the documents list shown.
4. Help the user collect the documents shown on that page. Do not guess which documents are needed.
5. For tracking, read the status for the application number and report it.
6. If the site is down, shows an error page or a 502/503, stop, say the portal is unavailable, and ask the user to try later; do not retry in a loop.
7. If a captcha or OTP appears, ask the user to type it in the browser themselves; never guess it or bypass it.
8. If the page looks different from these steps or the menu item is missing, say so and point the user to the official page in Sources instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep passwords, OTPs or login details after the task.

## Reply

Status or required documents first, then what the user must do next.
Reply in the user's language, short, with the key fact first.

## Sources

https://tnpds.gov.in
https://tnpds.gov.in/pages/home.xhtml
