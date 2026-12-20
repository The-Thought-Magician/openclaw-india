---
name: in-tg-transport-dl-status
description: Check learner licence and driving licence application status, test slot and renewal steps on Parivahan Sarathi for TG or AP (LL, DL, Sarathi).
homepage: https://transport.telangana.gov.in
metadata:
  {
    "openclaw": { "emoji": "🪪", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["drivers", "young adults"],
        "evidence": "https://sarathi.parivahan.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Driving licence / learner licence status (TG/AP)

## When to use

- "LL test slot book"
- "DL status check"
- "Mera driving licence ka status dekhna hai"
- "డ్రైవింగ్ లైసెన్స్ స్టేటస్ చూడండి"

## What you need

The application number and date of birth, or the licence number; the state (Telangana or Andhra Pradesh).

## Steps

1. Open https://sarathi.parivahan.gov.in in the OpenClaw browser and choose the state, Telangana or Andhra Pradesh.
2. For application status, open the application status option and enter the application number and date of birth.
3. For a test slot, open the slot booking option, enter the application number and read the available dates; show them to the user and ask which to take.
4. If a captcha or OTP appears, ask the user to type it in the browser themselves, or to send it in chat for this one use.
5. Read the status, the test date and the RTO office as shown.
6. For renewal, explain the steps the portal lists and link https://transport.telangana.gov.in for Telangana rules; do not state fees from memory.
7. If the page is down, slow or shows a maintenance notice, stop, tell the user it is an outage on the official side, and suggest trying again later.
8. If the page layout or field names differ from these steps, do not guess; tell the user what the page shows now and point to the linked official page.

## Approval

"Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use."

## Privacy

Show only the last four digits of the licence and application numbers; do not store date of birth.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits.

## Reply

Answer in the user's language, in Telugu, Hindi or English as they wrote.
Put the key fact first (status, amount, date or answer), then the next action.
Keep it short.

## Sources

https://sarathi.parivahan.gov.in
https://transport.telangana.gov.in
