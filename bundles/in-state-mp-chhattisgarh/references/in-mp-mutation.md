---
name: in-mp-mutation
description: Track mutation (namantaran) status after a land sale or inheritance on MP Bhulekh (namantaran, mutation, Bhulekh, intkal, tehsil)
homepage: https://mpbhulekh.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📑", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["buyers", "farmers", "heirs"],
        "evidence": "https://services.india.gov.in/service/detail/check-online-land-records-madhya-pradesh",
        "checked": "2026-12-19",
      },
  }
---

# MP namantaran (mutation) status

## When to use

- "namantaran ka status"
- "mutation kitne din me hoga"
- "Track my land mutation in MP"

## What you need

The mutation or case number if the user has it, or district, tehsil, village and khasra number. The user logs in if the portal asks.

## Steps

1. Open https://mpbhulekh.gov.in/ (landrecords.mp.gov.in is unverified; use it only if the user says they use it) in the OpenClaw browser. If the page shows a maintenance note or does not load, tell the user, do not guess, and suggest trying later or checking the linked official page.
2. Find the namantaran or mutation status option.
3. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
4. Read the case number, stage and date as shown. For the legal time limit, tell the user to check the service page; do not state one from memory. If the case is stuck, advise to ask the tehsil office or use the Lok Seva guarantee skill in-mp-lokseva-status.
5. If the page layout has changed and you cannot find the item, describe what you see and point the user to the linked official page; do not click unrelated buttons.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language (Hindi or English).
Give the stage and date, then what to do next.

## Sources

https://mpbhulekh.gov.in/
https://services.india.gov.in/service/detail/check-online-land-records-madhya-pradesh
