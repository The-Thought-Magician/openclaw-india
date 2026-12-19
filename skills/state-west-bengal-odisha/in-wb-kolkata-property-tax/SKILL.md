---
name: in-wb-kolkata-property-tax
description: Look up and pay Kolkata Municipal Corporation property tax and explain the bill and rebate (KMC property tax, assessee number, tax koto).
homepage: https://www.kmcgov.in
metadata:
  {
    "openclaw": {
      "emoji": "🏢",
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
        "property owners"
      ],
      "evidence": "https://www.kmcgov.in",
      "checked": "2026-12-19"
    }
  }
---

# KMC property tax

## When to use

- "KMC tax koto bakhi ache?"
- "Kolkata property tax kaise bharein?"
- "Explain my KMC property tax bill"

## What you need

The assessee number or the property address, and a photo of the bill if the user has one.

## Steps

1. Open https://www.kmcgov.in and find the property tax or e-payment section. If the site does not load or times out, do not retry in a loop; tell the user the portal is down and to try later.
2. Enter the assessee number or search details the user gave you.
3. Read the dues, the period and any rebate or interest line shown. Do not calculate or guess amounts the page does not show.
4. If the user sends a bill, read it and explain each line: period, tax, interest and total.
5. Say the rebate dates only if the page shows them; otherwise tell the user to check the KMC page.
6. Payment is made only by the user. After approval below, you may open the payment page, but the user types any payment detail.
7. If a captcha appears, ask the user to read it from the screen and type it in chat; never try to solve it yourself.
8. If the page layout has changed and a field or link is missing, stop, describe what you see, and point the user to the official page in Sources.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Show assessee, bank and card numbers back only as the last four digits.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or what is missing), then the next action. Say that portal details can change and that the official page is the final word.

## Sources

https://www.kmcgov.in
