---
name: in-tg-welfare-indiramma-housing
description: Check Indiramma Indlu housing beneficiary and instalment status in Telangana (Indiramma illu, housing scheme, beneficiary list).
homepage: https://indirammaindlu.telangana.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏗️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["bpl families", "rural"],
        "evidence": "https://indirammaindlu.telangana.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Indiramma Indlu housing status (TG)

## When to use

- "Indiramma illu list lo na peru"
- "Indiramma awas mein mera naam hai kya?"
- "ఇందిరమ్మ ఇళ్ల జాబితాలో నా పేరు ఉందా"

## What you need

The applicant's name, village or ward, mandal and district, and the application or Praja Palana number if the user has it.

## Steps

1. Open https://indirammaindlu.telangana.gov.in in the OpenClaw browser and find the beneficiary search option.
2. Search by the application number, or by name with district, mandal and village as the page asks.
3. If a captcha or OTP appears, ask the user to type it in the browser themselves, or to send it in chat for this one use.
4. Read whether the name is listed, the stage of the house and each instalment status as the page shows.
5. If the name is not found, do not say the user is rejected. Tell the user to ask at the mandal or municipal office and to check their application number.
6. This skill only reads status; do not submit or edit anything.
7. If the page is down, slow or shows a maintenance notice, stop, tell the user it is an outage on the official side, and suggest trying again later.
8. If the page layout or field names differ from these steps, do not guess; tell the user what the page shows now and point to the linked official page.

## Approval

"Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use."

## Privacy

Do not store the applicant's Aadhaar, bank or ration card numbers; show only the last four digits.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits.

## Reply

Answer in the user's language, in Telugu, Hindi or English as they wrote.
Put the key fact first (status, amount, date or answer), then the next action.
Keep it short.

## Sources

https://indirammaindlu.telangana.gov.in
