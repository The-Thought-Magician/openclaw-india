---
name: in-wb-ration-card
description: Check West Bengal ration card (Khadya Sathi) status, name correction and nearest ration shop (digital ration card, khadya sathi, PDS).
homepage: https://food.wb.gov.in
metadata:
  {
    "openclaw": { "emoji": "🍚", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["bn", "hi", "en"],
        "users": ["low-income", "rural"],
        "evidence": "https://food.wb.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Ration card status and correction

## When to use

- "ration card e naam bhul"
- "Mera ration card ka status batao"
- "Find my nearest ration shop"

## What you need

The application number or ration card number, and the user's login if the portal asks. For a correction, ask what is wrong and what it should be.

## Steps

1. Open https://food.wb.gov.in in the OpenClaw browser. There is no open API, so use the pages.
2. Find the digital ration card or application status service and enter the number the user gave.
3. Read the status and any remark. For a correction, read the page's list of documents and share it.
4. For a nearest shop, use the portal's shop or dealer search if it has one; otherwise say so and point to the local food office.
5. If a captcha or OTP appears, stop and ask the user to enter it. If the site is down, times out or looks different from these steps, say so, do not guess, and send the user to the linked official page to check.
6. Do not submit a correction yourself unless the user asks; then follow the Approval section.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: card or application status. Then the next action. Reply in the user's language.

## Sources

https://food.wb.gov.in
