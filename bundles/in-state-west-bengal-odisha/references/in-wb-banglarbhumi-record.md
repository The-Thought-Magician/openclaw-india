---
name: in-wb-banglarbhumi-record
description: Look up a West Bengal land record (RoR, khatian, plot) and map by district, mouza and plot on Banglar Bhumi (khatian, jomi, RoR, dag number).
homepage: https://banglarbhumi.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🗺️",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "state-west-bengal-odisha",
      "access": "browser_login",
      "languages": [
        "bn",
        "hi",
        "en"
      ],
      "users": [
        "farmers",
        "property buyers",
        "rural"
      ],
      "evidence": "https://banglarbhumi.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Land record (khatian) lookup

## When to use

- "amar jomir khatian dekhao"
- "West Bengal land record plot number se dekhna hai"
- "Find the khatian for this plot"

## What you need

District, block, mouza (or mouza and JL number), and the khatian or plot (dag) number. Ask for any missing one.

## Steps

1. Open https://banglarbhumi.gov.in and go to the public land record or khatian and plot search. If the site does not load or times out, do not retry in a loop; tell the user the portal is down and to try later.
2. Select district, block and mouza exactly as the user gave them. Choose search by plot or by khatian.
3. Enter the number the user gave. If a captcha appears, ask the user to read it from the screen and type it in chat; never try to solve it yourself.
4. Read owner names, khatian number, plot area and land class from the result. Do not guess any field the page does not show.
5. If the record shows an error, tell the user to apply for correction at the Block Land and Land Reforms Office and share the official correction page on the portal if there is one.
6. The portal result is for information; for legal use the user needs the certified copy, which the portal explains.
7. If the page layout has changed and a field or link is missing, stop, describe what you see, and point the user to the official page in Sources.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Do not store owner names or plot details beyond this chat unless the user asks.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or what is missing), then the next action. Say that portal details can change and that the official page is the final word.

## Sources

https://banglarbhumi.gov.in
