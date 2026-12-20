---
name: in-power-outage
description: Check a scheduled power outage and file a complaint with the state discom such as MSEDCL or BESCOM (light gayi, bijli gul, power cut).
homepage: https://www.mahadiscom.in/
metadata:
  {
    "openclaw": {
      "emoji": "💡",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "local-environment",
      "access": "browser_login",
      "languages": [
        "en",
        "hi",
        "mr"
      ],
      "users": [
        "farmers",
        "households",
        "shopkeepers"
      ],
      "evidence": "https://consumerhelpline.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# Power cut and outage report

## When to use

- "light kab aayegi?"
- "बिजली गुल है शिकायत"
- "Is there a planned power cut in my area tomorrow?"

## What you need

The state and discom, consumer number (show only the last four digits back), the area, and when the power went off.
The user signs in to the discom portal.

## Steps

1. Find the discom from the bill or the state. For Maharashtra use https://www.mahadiscom.in/ and https://wss.mahadiscom.in/wss; for Bengaluru use https://bescom.karnataka.gov.in/.
2. Open the discom portal in the browser and look for planned outage notices before filing a fault.
3. If the outage is not planned, use the portal's complaint option with the consumer number and area. Check the Maharashtra app page https://www.mahadiscom.in/msedcl_mobile_app/ if the user prefers an app.
4. Ask the user to sign in and type any captcha or OTP.
5. If the discom portal is down or has no complaint page for the state, use https://consumerhelpline.gov.in/ as the fallback and say to check that page for the process.
6. If a wire is down or sparking, tell the user to keep away and use `in-tree-fall-hazard`.
7. Show the complaint, then follow the Approval rule. Note the complaint number.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep names, phone numbers, addresses or exact location after the task.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language. First line: planned outage found (time) or complaint filed with number. Then when to check again.

## Sources

https://www.mahadiscom.in/
https://wss.mahadiscom.in/wss
https://www.mahadiscom.in/msedcl_mobile_app/
https://bescom.karnataka.gov.in/
https://consumerhelpline.gov.in/
