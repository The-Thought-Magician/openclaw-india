---
name: in-fir-online
description: Lodge an online e-FIR for unknown accused or a police complaint in UP and track it (online FIR, mobile chori, UPCOP, CCTNS).
homepage: https://uppolice.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🚓", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["everyone", "urban", "women"],
        "evidence": "https://uppolice.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Lodge online FIR / complaint

## When to use

- "mobile chori ho gaya FIR"
- "online FIR kaise karein?"
- "File an e-FIR for a stolen vehicle in UP"

## What you need

What happened, when and where, a description of what was lost or stolen with identifiers, and the user's contact details. Whether the accused is known or unknown.

## Steps

1. First ask: is anyone in danger now? If so, tell the user to call 112 first.
2. Ask whether the accused is known. e-FIR is only for cases with an unknown accused; other cases need a visit to the police station. Tell the user this before going on.
3. Open https://uppolice.gov.in/ in the OpenClaw browser and go to citizen services for e-FIR or complaint. The UPCOP app is another route. Read the categories and rules on the page.
4. Prepare the text from the user's account: date, time, place, what happened, items with identifiers. Do not add facts. Ask the user to log in and type any OTP or captcha.
5. Stop at review and show everything. Submit only after the Approval step. Give the user the reference number shown and say to check the page for any follow-up such as verification at a police station.
6. If the site is down or has changed, tell the user to go to the nearest police station.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the complaint text, phone numbers or ID numbers after the chat. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or the answer), then the next action.

## Sources

https://uppolice.gov.in/
