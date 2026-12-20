---
name: in-aadhaar-misuse-check
description: See where your Aadhaar was used, lock biometrics and get a masked copy (Aadhaar authentication history, biometric lock, UIDAI)
homepage: https://myaadhaar.uidai.gov.in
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
      "area": "scams-safety",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "everyone"
      ],
      "evidence": "https://myaadhaar.uidai.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Check where my Aadhaar was used

## When to use

- "Mere Aadhaar ka kahan use hua"
- "Lock Aadhaar biometrics"
- "Mera Aadhaar kisi ne misuse to nahi kiya? History dikhao"

## What you need

The user's Aadhaar number (or Virtual ID) and the mobile number linked to it. The user must be at their own machine, because UIDAI sends an OTP to that mobile.

## Steps

1. Open https://myaadhaar.uidai.gov.in in the OpenClaw browser and start the login.
2. Ask the user to type the Aadhaar number, the captcha and the OTP themselves. Do not read the OTP from messages unless the user sends it in chat for this one use.
3. Open Authentication History. Choose the date range and number of records the page offers, then read each entry: date and time, authentication type, the requesting organisation and the result.
4. Point out entries the user does not recognise, or ones from a time they were not using Aadhaar. Do not call an entry fraud on your own; say it needs a check by the user.
5. If the user asks, open the Lock/Unlock Biometrics option and show what will change. Lock only after the approval below. Tell the user that a locked biometric must be unlocked before they use fingerprint or iris authentication again.
6. If the user wants a masked Aadhaar, use the masked option on the download page after login, if the portal offers it, and send the file only to the user.
7. For a misuse the user did not make, tell them to use the complaint options on the UIDAI site. If the page is down, has changed, or shows an error, stop, tell the user, and point them to the linked official page to finish by hand.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language. First line: how many entries you found and whether any look unfamiliar. Then list unfamiliar entries (date, organisation). End with the next action, for example "Lock biometrics now?".

## Sources

https://myaadhaar.uidai.gov.in
