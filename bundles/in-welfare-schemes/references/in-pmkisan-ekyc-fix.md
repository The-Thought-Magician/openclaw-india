---
name: in-pmkisan-ekyc-fix
description: Guide a farmer through PM-Kisan OTP eKYC, face authentication or CSC biometric when eKYC fails (PM Kisan eKYC, OTP, face auth, CSC).
homepage: https://pmkisan.gov.in/
metadata:
  {
    "openclaw": { "emoji": "✅", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi", "bn", "ta"],
        "users": ["elders", "farmers"],
        "evidence": "https://www.angelone.in/news/government-schemes/pm-kisan-23rd-instalment-not-received-check-status-fix-ekyc-and-raise-complaint-to-get-2-000-instalment",
        "checked": "2026-12-19",
      },
  }
---

# Fix PM-Kisan eKYC

## When to use

- "PM Kisan eKYC OTP nahi aa raha"
- "ई-केवाईसी कैसे करें"
- "eKYC fail ho raha hai, kya karein?"

## What you need

The farmer's Aadhaar-linked mobile number, whether the phone is a smartphone, and the error shown. The user does the Aadhaar OTP and face scan.

## Steps

1. Ask which error: OTP not arriving, wrong Aadhaar, face scan failing, or eKYC shown as pending.
2. Open https://pmkisan.gov.in/ in the OpenClaw browser and find eKYC in the Farmers Corner. Tell the user the ways the page offers today: OTP eKYC, the PM-Kisan mobile app with face authentication, or biometric at a CSC.
3. For OTP eKYC, the user enters the Aadhaar number and the OTP sent to the Aadhaar-linked mobile themselves. If the OTP does not arrive, the mobile may not be linked to Aadhaar; the user should update it through the official Aadhaar process.
4. For face authentication, tell the user to use the PM-Kisan app named on the page, in good light, and do the face scan themselves.
5. If neither works, help find the nearest CSC from the official CSC locator if the page links one, otherwise tell the user to ask at the local CSC or agriculture office.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves; never guess or bypass it.
7. If the portal is down, slow or the page looks different from these steps, do not guess: tell the user, give the official link and ask them to try later or check the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.


## Reply

Answer in the user's language, short, with the key fact first, then the next action.


## Sources

https://pmkisan.gov.in/
https://www.angelone.in/news/government-schemes/pm-kisan-23rd-instalment-not-received-check-status-fix-ekyc-and-raise-complaint-to-get-2-000-instalment
