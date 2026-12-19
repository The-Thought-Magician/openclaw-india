---
name: in-mp-girdawari
description: Check the crop entry (girdawari) recorded for a plot on MP Bhulekh (girdawari, khasra, fasal entry, Bhulekh MP, kisan)
homepage: https://mpbhulekh.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🌾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["farmers"],
        "evidence": "https://services.india.gov.in/service/detail/check-online-land-records-madhya-pradesh",
        "checked": "2026-12-19",
      },
  }
---

# MP girdawari crop entry check

## When to use

- "girdawari me meri fasal"
- "khasra number se fasal entry dekho"
- "Is my crop recorded in girdawari?"

## What you need

District, tehsil, village and khasra number of the plot, and the season or year.

## Steps

1. Open https://mpbhulekh.gov.in/ in the OpenClaw browser. If the page shows a maintenance note or does not load, tell the user, do not guess, and suggest trying later or checking the linked official page.
2. Open the khasra or land record lookup and choose district, tehsil and village.
3. Enter the khasra number and look for the crop or girdawari details for the season.
4. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
5. Read the crop name, area and season shown for the plot. If no crop entry appears, say it is not shown and tell the user to ask the patwari or the tehsil office.
6. If the page layout has changed and you cannot find the item, describe what you see and point the user to the linked official page; do not click unrelated buttons.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language (Hindi or English).
State the crop entry for the plot, or that none is shown, then the next step.

## Sources

https://mpbhulekh.gov.in/
https://services.india.gov.in/service/detail/check-online-land-records-madhya-pradesh
