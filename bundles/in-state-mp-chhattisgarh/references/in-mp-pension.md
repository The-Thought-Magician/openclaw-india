---
name: in-mp-pension
description: Check MP old-age, widow or disabled pension status on the state pension portal (vridha pension, vidhwa pension, divyang pension, Samagra)
homepage: https://sspensionmp.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "👵",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "state-mp-chhattisgarh",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "divyang",
        "elders",
        "widows"
      ],
      "evidence": "https://services.india.gov.in/service/detail/madhya-pradesh-e-district-services-1",
      "checked": "2026-12-19"
    }
  }
---

# Check MP social security pension

## When to use

- "Vridha pension kab aayegi"
- "Meri widow pension ka status batao"
- "Has my disability pension been credited?"

## What you need

The pensioner's Samagra ID or pension ID, or the name and village or ward. The user must log in on the portal themselves.

## Steps

1. Open https://sspensionmp.gov.in/ in the OpenClaw browser. If the user is not logged in, ask them to log in themselves; never ask for their password in chat.
2. Go to the section for pension status or beneficiary search. Menu names can change, so look for the closest match on the home page.
3. Fill or read these fields: Samagra ID or pension ID, name, district. Confirm each value with the user before entering it.
4. Read the status, the last payment month and any reason shown for a stop, such as a pending e-KYC or life certificate.
5. If a captcha or OTP appears, stop and ask the user to type it or send it in chat for this one use.
6. If the site is down, slow or looks different from this guide, say so, do not guess, and give the official link so the user can try later or visit the local office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Show only the last four digits of Samagra ID, bank account and Aadhaar.

## Reply

Answer in the user's language, short. Say the status and last payment month first, then what to do if payment is stopped: contact the local body or panchayat office, or check the portal page.

## Sources

https://sspensionmp.gov.in/
https://services.india.gov.in/service/detail/madhya-pradesh-e-district-services-1
