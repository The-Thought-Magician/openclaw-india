---
name: in-mp-mining-pass
description: Verify an MP sand or gravel (ret) transit pass on the mining portal (ret ka pass, transit pass, mining pass, MP mining)
homepage: https://mpmining.gov.in/
metadata:
  {
    "openclaw": { "emoji": "⛏️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["builders"],
        "evidence": "https://services.india.gov.in/service/detail/madhya-pradesh-e-district-services-1",
        "checked": "2026-12-19",
      },
  }
---

# MP sand and gravel transit pass check

## When to use

- "ret ka pass"
- "transit pass check karna hai"
- "Verify my sand transit pass in MP"

## What you need

The transit pass number, vehicle number and date shown on the pass, or a photo of it. The user logs in if the portal asks.

## Steps

1. Open https://mpmining.gov.in/ in the OpenClaw browser. If the page shows a maintenance note or does not load, tell the user, do not guess, and suggest trying later or checking the linked official page.
2. Find the transit pass or e-pass verification option.
3. Enter the pass number or vehicle number as the user gave it.
4. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
5. Read the pass status, material, quantity, vehicle, from and to places and validity as shown. If the pass is not found, say it could not be verified and advise the user to contact the mining office, not to buy more material on it.
6. If the page layout has changed and you cannot find the item, describe what you see and point the user to the linked official page; do not click unrelated buttons.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language (Hindi or English).
Say valid, not found or expired, then the key fields.

## Sources

https://mpmining.gov.in/
https://services.india.gov.in/service/detail/madhya-pradesh-e-district-services-1
