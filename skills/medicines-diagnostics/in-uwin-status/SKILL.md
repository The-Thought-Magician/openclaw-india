---
name: in-uwin-status
description: Check a child's vaccine doses given and due on U-WIN and get the vaccination certificate (U-WIN, tika, immunisation record, CoWIN certificate)
homepage: https://uwin.mohfw.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "👶",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "medicines-diagnostics",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "parents"
      ],
      "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2079025",
      "checked": "2026-12-19"
    }
  }
---

# U-WIN record and vaccination certificate

## When to use

- "U-WIN mein bachche ka record dekho"
- "Download my child's vaccination certificate"
- "Bachche ka agla tika kab hai"

## What you need

The parent's registered mobile number and the child's name. The user must receive the OTP. For a COVID certificate, the user needs the CoWIN login.

## Steps

1. Open https://uwin.mohfw.gov.in in the OpenClaw browser. It is a JavaScript app; wait for it to load.
2. Choose the citizen or parent sign-in, enter the mobile number, and ask the user to type or send the OTP.
3. Open the child's record and read doses given with dates and doses due.
4. If the user wants a certificate, look for a download option and save it only if the user asks. Portal features are not verified in detail, so describe what you see.
5. For a COVID certificate, use https://www.cowin.gov.in with the user's own OTP.
6. If the portal is down or the child is not found, tell the user to ask the vaccination centre or ASHA worker.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep medical reports, photos or ID numbers after the task unless the user asks. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short. Give the key fact first, then the next action. This is not medical advice; for any decision, point to the doctor or the official helpline on the linked page.

## Sources

https://uwin.mohfw.gov.in
https://pib.gov.in/PressReleasePage.aspx?PRID=2079025
