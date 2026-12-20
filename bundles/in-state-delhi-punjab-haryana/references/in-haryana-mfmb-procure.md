---
name: in-haryana-mfmb-procure
description: Explain Haryana e-Kharid gate pass, procurement dates and payment status for farmers (gate pass, mandi, MSP, arhtiya, MFMB)
homepage: https://fasal.haryana.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚜", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["arhtiyas", "farmers"],
        "evidence": "https://ekharid.haryana.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Mandi procurement and gate pass (e-Kharid)

## When to use

- "Gate pass ban gaya kya?"
- "फसल की पेमेंट कब आएगी, e-Kharid पर देखो"
- "Check my e-Kharid gate pass status"

## What you need

The farmer's MFMB ID and the crop and mandi. e-Kharid login uses the MFMB ID; ask the user to sign in.
Ask for anything missing before you start.

## Steps

1. Open https://ekharid.haryana.gov.in in the OpenClaw browser and ask the user to sign in themselves with the registered mobile number; the user types the OTP and any captcha.
2. Find the gate pass or crop sale section. Read each gate pass: crop, mandi, date and status.
3. If no gate pass exists, tell the user the crop must first be registered on https://fasal.haryana.gov.in (see in-haryana-mfmb) and ask them to check the e-Kharid page for the process.
4. Read the payment status shown against the sale. Do not guess payment dates; if none is shown, say so.
5. Never generate or change a gate pass without the user's yes; show the details first.
6. If the page is down, times out or looks different from these steps, do not guess. Tell the user, give the official link and ask them to try later or check the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep bank account numbers or MFMB IDs; show only the last four digits.

## Reply

Reply in the user's language, short, with the key fact first.
First line: gate pass or payment status, then what to do next.
Do not give legal advice; for decisions point to the official office.

## Sources

https://ekharid.haryana.gov.in
https://fasal.haryana.gov.in
