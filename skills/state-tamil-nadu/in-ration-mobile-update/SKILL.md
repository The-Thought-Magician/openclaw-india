---
name: in-ration-mobile-update
description: Update the mobile number on a Tamil Nadu ration card through TNPDS (ration card mobile change, TNPDS, kudumba attai mobile).
homepage: https://tnpds.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "📱",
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
        "families"
      ],
      "evidence": "https://tnpds.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Ration mobile number update

## When to use

- "Ration card mobile number change"
- "ரேஷன் கார்டில் மொபைல் எண் மாற்ற வேண்டும்"
- "Ration card ka mobile number badalna hai"

## What you need

The ration card number, the new mobile number, and the user's own access to the OTP phone. Ask for what is missing.

## Steps

1. Open https://tnpds.gov.in in the OpenClaw browser.
2. Ask the user to log in with mobile OTP themselves. If the old number is lost, the OTP cannot arrive; then tell the user to ask the local ration shop or taluk supply office.
3. Find the option to update the mobile number. If the portal does not offer it, say so and do not guess another route.
4. Fill only the new mobile number and the card number. Show them to the user before submitting.
5. After submission, ask the user to type the OTP sent to the new number themselves, then read the confirmation.
6. If the site is down, shows an error page or a 502/503, stop, say the portal is unavailable, and ask the user to try later; do not retry in a loop.
7. If a captcha or OTP appears, ask the user to type it in the browser themselves; never guess it or bypass it.
8. If the page looks different from these steps or the menu item is missing, say so and point the user to the official page in Sources instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep passwords, OTPs or login details after the task.

## Reply

Done or not done first, then what to check.
Reply in the user's language, short, with the key fact first.

## Sources

https://tnpds.gov.in
