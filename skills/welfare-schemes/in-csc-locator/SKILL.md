---
name: in-csc-locator
description: Find the nearest Common Service Centre for biometric, eKYC or scheme forms (CSC, Jan Seva Kendra, najdeeki CSC, Aadhaar centre).
homepage: https://www.csc.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "📍",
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
        "rural"
      ],
      "evidence": "https://pgportal.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# Nearest CSC or Jan Seva Kendra

## When to use

- "Najdeeki CSC kahan hai"
- "Where is the nearest CSC to do eKYC?"

## What you need

Village or town, district and state or PIN code, and what service is needed.

## Steps

1. Ask for the PIN code or village, district and state.
2. Open https://www.csc.gov.in/ and look for its Find CSC link. The old addresses findmycsc.nic.in and locator.csccloud.in were not verified, so do not use them.
3. Fill the public search form with the location and run it. Ask the user to type a captcha if shown.
4. Read the nearest centres: name, address and contact as shown. List up to three.
5. Tell the user to call before going and to say what service is needed, since not every CSC offers every service; for Aadhaar biometric updates also point to UIDAI centres via https://myaadhaar.uidai.gov.in/.
6. If the locator is down or has changed, say so and suggest asking at the gram panchayat or block office. If the site is down, slow or looks different from this description, stop, tell the user, and give the link to retry later; do not guess fields.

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

https://www.csc.gov.in/
https://myaadhaar.uidai.gov.in/
