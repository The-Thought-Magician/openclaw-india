---
name: in-verify-cab-driver
description: Check a cab or auto number plate against Parivahan vehicle details before boarding (vehicle number check, Parivahan, mParivahan, cab safety)
homepage: https://vahan.parivahan.gov.in/nrservices/
metadata:
  {
    "openclaw": { "emoji": "🚕", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "scams-safety",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["night travellers", "women"],
        "evidence": "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/oct/doc2025108661001.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Check cab or auto before boarding

## When to use

- "Ye gaadi number sahi hai kya?"
- "Check vehicle details DL1XXX"
- "Verify the cab number plate before I get in"

## What you need

The vehicle registration number, and the ride app details (car model, colour, driver name) to compare.
The user's own browser with browser.enabled.

## Steps

1. Ask for the plate number and what the ride app shows for model and colour. If a photo of the plate is sent, read it.
2. Open https://vahan.parivahan.gov.in/nrservices/ in the OpenClaw browser and go to the vehicle search. There is no open API. The page asks for a captcha and may ask for a mobile OTP; ask the user to solve and type them. If the page is down or changed, point to the mParivahan app.
3. Enter the plate and read what the page shows (for example make, class, fuel and registration state). The page may hide owner details; use only what it shows.
4. Compare with the ride app: model, colour and state. A mismatch is a warning; tell the user not to board and to cancel the ride.
5. This tells whether the plate exists and fits the vehicle; it does not prove the driver is safe. Tell the user to share the ride details with a trusted contact (`in-safe-travel-share-location`).
6. If the user feels unsafe, call 112.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the plate number or owner details after the check.
Never store full Aadhaar, PAN, bank account or card numbers, OTPs or PINs in memory or files; show only the last four digits back.

## Reply

First line: matches or does not match the ride app. Then the vehicle details found and what to do.
Reply in the user's language (Hindi, Hinglish or English), short, with the key fact first, then the next action.

## Sources

https://vahan.parivahan.gov.in/nrservices/
https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/oct/doc2025108661001.pdf
