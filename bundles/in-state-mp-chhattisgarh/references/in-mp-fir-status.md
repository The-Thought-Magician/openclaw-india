---
name: in-mp-fir-status
description: Check an MP Police FIR copy and complaint status on the citizen portal after the user logs in (FIR copy, FIR status, thana, MP Police)
homepage: https://citizen.mppolice.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🚓", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://mppolice.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# MP FIR and complaint status

## When to use

- "FIR ki copy"
- "complaint status"
- "Download my FIR from MP Police"

## What you need

The FIR or complaint number, the district and police station, and the date. The user logs in themselves.

## Steps

1. Open https://citizen.mppolice.gov.in/ in the OpenClaw browser. If the page shows a maintenance note or does not load, tell the user, do not guess, and suggest trying later or checking the linked official page.
2. Find the FIR search, FIR copy or complaint status option in the citizen services menu.
3. Enter the district, police station and FIR or complaint number as the user gave them.
4. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
5. Read the FIR number, date, sections shown and the current status. Download the FIR copy only after the user says yes.
6. If the page layout has changed and you cannot find the item, describe what you see and point the user to the linked official page; do not click unrelated buttons.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

An FIR can name victims; do not keep names or contact details from it. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language (Hindi or English).
Give FIR number, status and date, then what to do next. For urgent danger say to contact the police directly; do not quote a number unless the official page shows it.

## Sources

https://citizen.mppolice.gov.in/
https://mppolice.gov.in/
