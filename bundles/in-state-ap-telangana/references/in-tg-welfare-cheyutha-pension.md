---
name: in-tg-welfare-cheyutha-pension
description: Check Aasara or Cheyutha pension status and payment date for Telangana from SERP or Mee Seva (Aasara pension, Cheyutha, old age pension, widow pension).
homepage: https://meeseva.telangana.gov.in
metadata:
  {
    "openclaw": { "emoji": "👵", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["disabled", "elders", "widows"],
        "evidence": "https://www.serp.telangana.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Aasara/Cheyutha pension status (TG)

## When to use

- "Aasara pension eppudu vasthundi"
- "Mera pension kab aayega?"
- "ఆసరా పెన్షన్ ఎప్పుడు వస్తుంది"

## What you need

The pension ID or Aadhaar-linked details the page asks for, the name, village and mandal.

## Steps

1. Open https://www.serp.telangana.gov.in in the OpenClaw browser and find the pension search or status option.
2. Enter the pension ID, or the name, village and mandal as the page allows.
3. If a captcha or OTP appears, ask the user to type it in the browser themselves, or to send it in chat for this one use.
4. Read the pension type, the status and the last payment or next payment date as shown.
5. If the pension is stopped or pending, say what the page shows and tell the user to meet the local MPDO or municipal office, or to ask at a Mee Seva centre (https://meeseva.telangana.gov.in).
6. This skill only reads status; do not apply or edit anything.
7. If the page is down, slow or shows a maintenance notice, stop, tell the user it is an outage on the official side, and suggest trying again later.
8. If the page layout or field names differ from these steps, do not guess; tell the user what the page shows now and point to the linked official page.

## Approval

"Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use."

## Privacy

Show only the last four digits of pension and Aadhaar numbers; do not store bank details.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits.

## Reply

Answer in the user's language, in Telugu, Hindi or English as they wrote.
Put the key fact first (status, amount, date or answer), then the next action.
Keep it short.

## Sources

https://www.serp.telangana.gov.in
https://meeseva.telangana.gov.in
