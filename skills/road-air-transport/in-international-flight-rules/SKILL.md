---
name: in-international-flight-rules
description: Check passport, visa and emigration (ECR) rules for an international trip (Dubai visa, ECR passport, emigrate, visa on arrival, NRI travel).
homepage: https://www.mea.gov.in
metadata:
  {
    "openclaw": { "emoji": "🛂", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en", "ml", "te"],
        "users": ["gig workers", "migrant workers", "nris"],
        "evidence": "https://emigrate.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Rules for an international flight

## When to use

- "Dubai jaane ke liye kya chahiye"
- "Do I need ECR clearance to fly to Saudi Arabia for work?"
- "Passport kitne mahine valid hona chahiye"

## What you need

The destination country, the purpose (work, visit, study), and the passport type or ECR/ECNR status if the user knows it.
If the user sends a passport page photo, read only the expiry date and the ECR/ECNR mark.

## Steps

1. Ask the destination and purpose. Workers going for a job abroad are the ones most likely to need emigration clearance.
2. Open https://emigrate.gov.in/ and read the public pages on who needs emigration clearance and the ECR categories. Log in only if the user wants to check their own case.
3. Open https://www.mea.gov.in and look for the passport, visa and travel-advisory pages for the destination.
4. Tell the user to confirm visa-on-arrival, e-visa and passport-validity rules on the destination country's embassy or official immigration site, and with the airline. IATA Timatic is paid, so do not claim to use it.
5. If the user wants their emigrate account checked, ask them to log in to the portal in the browser. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves.
6. If the page is down, has changed or does not match these steps, say so, give the link and ask the user to check it.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store passport numbers beyond the last four characters.
Never store full Aadhaar, PAN, bank account or card numbers.

## Reply

Start with the answer in the user's language: what is needed for that destination and whether ECR clearance may apply.
Then list what to check on the official pages.
Say that rules change and the official page and the airline decide.

## Sources

https://emigrate.gov.in/
https://www.mea.gov.in
