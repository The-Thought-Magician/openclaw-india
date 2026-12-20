---
name: in-od-paddy-procurement
description: Book or check a paddy sale slot, procurement and payment status on the Odisha mandi portal (dhana bikri, paddy mandi, MSP).
homepage: https://pdsodisha.gov.in
metadata:
  {
    "openclaw": { "emoji": "🌾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["or", "hi", "en"],
        "users": ["farmers"],
        "evidence": "https://foododisha.in",
        "checked": "2026-12-19",
      },
  }
---

# Paddy mandi slot and procurement status

## When to use

- "dhana bikri slot"
- "Mera dhaan bechne ka slot kab hai Odisha mein"
- "Check my paddy payment status"

## What you need

Farmer ID or registration number, mobile number, and the mandi or block.

## Steps

1. Open https://pdsodisha.gov.in and https://foododisha.in in the OpenClaw browser and find the farmer or paddy procurement link.
2. Have the user log in. If a captcha or OTP appears, ask the user to type it themselves.
3. To check, read the slot date, mandi, quantity sold and payment status.
4. To book, choose the mandi and the open slot with the user and stop before submit.
5. If no slots are open, say so and say to check again later.
6. If the page is down, times out or looks different from this description, tell the user, give the link and ask them to try later; do not guess values.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep names, ID numbers or application details after the answer unless the user asks for a reminder.

## Reply

Reply in the user's language (Odia, Hindi or English), short.
Slot or payment status first, then date and mandi, then the next step.

## Sources

https://pdsodisha.gov.in
https://foododisha.in
