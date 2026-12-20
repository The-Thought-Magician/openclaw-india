---
name: in-tg-welfare-prajapalana-application
description: Check Praja Palana application and six guarantees status on the Telangana portal (Praja Palana, abhaya hastham, guarantee status, application number).
homepage: https://prajapalana.telangana.gov.in
metadata:
  {
    "openclaw": { "emoji": "📝", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["all tg citizens"],
        "evidence": "https://prajapalana.telangana.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Praja Palana six guarantees application status

## When to use

- "Praja Palana application status"
- "Praja Palana ka status kaise dekhein?"
- "ప్రజాపాలన దరఖాస్తు స్థితి చూడండి"

## What you need

The Praja Palana application number from the receipt, and the applicant's details the page asks for.

## Steps

1. Open https://prajapalana.telangana.gov.in in the OpenClaw browser and find the application status option.
2. Enter the application number and any other field the page asks for.
3. If a captcha or OTP appears, ask the user to type it in the browser themselves, or to send it in chat for this one use.
4. Read the status for each guarantee or scheme shown, and the date and remark.
5. If the application is not found, ask the user to re-check the number from the receipt. If it still fails, tell them to contact the mandal or municipal office.
6. This skill only reads status; do not submit or edit any application.
7. If the page is down, slow or shows a maintenance notice, stop, tell the user it is an outage on the official side, and suggest trying again later.
8. If the page layout or field names differ from these steps, do not guess; tell the user what the page shows now and point to the linked official page.

## Approval

"Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use."

## Privacy

Do not store ration card, Aadhaar or bank numbers; show only the last four digits.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits.

## Reply

Answer in the user's language, in Telugu, Hindi or English as they wrote.
Put the key fact first (status, amount, date or answer), then the next action.
Keep it short.

## Sources

https://prajapalana.telangana.gov.in
