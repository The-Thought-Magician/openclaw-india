---
name: in-fir-status-4
description: Download a UP FIR copy or check a complaint status on the UP Police site (FIR ki copy, FIR search, UP Police).
homepage: https://uppolice.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📄", "requires": { "config": ["browser.enabled"] } },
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

# FIR copy / status

## When to use

- "FIR ki copy chahiye"
- "mere FIR ka status batao"
- "Download my FIR copy from UP Police"

## What you need

The police station, district, FIR number and year, or the complaint reference number. Ask for what is missing.

## Steps

1. Open https://uppolice.gov.in/ in the OpenClaw browser and find the FIR search or download page under citizen services. Say so if it has moved.
2. Enter district, police station, FIR number and year, or the reference number, as the page asks. Ask the user to type any OTP or captcha.
3. If the FIR is found, offer to download the PDF. Read the key points back: date, sections, status. Explain sections only as the document states them.
4. If it is not found, say so. Possible reasons: wrong number or year, not yet uploaded, or sensitive case. Suggest asking the police station.
5. Do not give legal advice. For next steps, point the user to the police station or a lawyer.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the FIR text, names or numbers after the chat. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or the answer), then the next action.

## Sources

https://uppolice.gov.in/
