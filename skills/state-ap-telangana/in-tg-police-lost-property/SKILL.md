---
name: in-tg-police-lost-property
description: File a lost property report and block a lost phone through CEIR in Telangana or AP (lost mobile, CEIR, IMEI block, lost document report).
homepage: https://tspolice.gov.in
metadata:
  {
    "openclaw": { "emoji": "📱", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["everyone"],
        "evidence": "https://ceir.sancharsaathi.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Lost mobile/document e-complaint

## When to use

- "Phone poindi complaint"
- "Mera phone kho gaya, block kaise karein?"
- "ఫోన్ పోయింది ఫిర్యాదు చేయాలి"

## What you need

The phone number and IMEI (from the box or the phone's purchase invoice), the place and date it was lost, an alternate number the user can receive OTP on, and the police complaint or FIR number if one exists.

## Steps

1. Tell the user to file the lost report first: for Telangana use the lost report option on https://tspolice.gov.in; for Andhra Pradesh use https://citizen.appolice.gov.in. Note the complaint number.
2. Open https://ceir.sancharsaathi.gov.in and find the option to block a lost or stolen mobile.
3. Fill the form from what the user gave: IMEI, phone details, lost place and date, complaint number, owner details. Ask the user for anything missing.
4. If a captcha or OTP appears, ask the user to type it in the browser themselves, or to send it in chat for this one use.
5. Show the filled form to the user. Submit only after approval.
6. Read back the request ID and tell the user to keep it; it is needed to unblock the phone if it is found.
7. If the page is down, slow or shows a maintenance notice, stop, tell the user it is an outage on the official side, and suggest trying again later.
8. If the page layout or field names differ from these steps, do not guess; tell the user what the page shows now and point to the linked official page.

## Approval

"Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use."

## Privacy

Show only the last four digits of the IMEI and phone number back to the user; do not store them.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits.

## Reply

Answer in the user's language, in Telugu, Hindi or English as they wrote.
Put the key fact first (status, amount, date or answer), then the next action.
Keep it short.

## Sources

https://ceir.sancharsaathi.gov.in
https://tspolice.gov.in
https://citizen.appolice.gov.in
