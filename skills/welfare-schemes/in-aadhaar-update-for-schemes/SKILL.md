---
name: in-aadhaar-update-for-schemes
description: Fix Aadhaar name, mobile or biometric details that block scheme payments (Aadhaar update, mobile link, DBT, UIDAI, myAadhaar).
homepage: https://myaadhaar.uidai.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🪪",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "welfare-schemes",
      "access": "browser_login",
      "languages": [
        "hi"
      ],
      "users": [
        "everyone"
      ],
      "evidence": "https://pgportal.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# Update Aadhaar for scheme linkage

## When to use

- "Aadhaar me mobile number badalna hai"
- "My scheme payment failed because my Aadhaar name does not match the bank"

## What you need

What is wrong (name, mobile, address or fingerprint), and the user's own login on myAadhaar. Ask for the rejection message from the scheme or bank if there is one.

## Steps

1. Ask which detail must change and why the scheme or bank rejected it.
2. Open https://myaadhaar.uidai.gov.in/ in the browser and ask the user to log in with their Aadhaar number and the OTP sent to the registered mobile. If a captcha or OTP appears, pause and ask the user to type it in the browser or send it in chat for this one use.
3. Open the update section and read which fields the portal allows online. Name, address and similar details may be online; mobile number and biometrics are not.
4. If the portal says the change needs an Aadhaar centre (always for biometrics, and for mobile number as shown on the page), tell the user to book or visit one through the UIDAI site, and list the documents the page names.
5. If the field is allowed online, fill only what the user confirmed and show it before submitting. Note the update request number the portal shows and tell the user to keep it.
6. After the update, tell the user to ask the scheme office or bank to re-seed or re-verify the Aadhaar. If the site is down, slow or looks different from this description, stop, tell the user, and give the link to retry later; do not guess fields.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, captcha text, login details or copies of documents after the task.

## Reply

Answer in the user's language, short.
First line: the key fact (status, eligibility, or what to do first).
Then the next action and the official link. Say plainly when the user must check the official page or visit an office.

## Sources

https://myaadhaar.uidai.gov.in/
https://pgportal.gov.in/
