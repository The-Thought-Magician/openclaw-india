---
name: in-property-tax-2
description: Check and pay UP nagar nigam or nagar palika house tax; no single state portal (house tax, ghar tax, property tax, nagar nigam).
homepage: https://nnnuttarpradesh.in/
metadata:
  {
    "openclaw": { "emoji": "🏠", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["everyone", "rural", "urban"],
        "evidence": "https://nnnuttarpradesh.in/",
        "checked": "2026-12-19",
      },
  }
---

# Municipal house tax lookup

## When to use

- "house tax kitna baki hai"
- "मेरे घर का हाउस टैक्स कितना बाकी है?"
- "Where do I pay property tax in my UP city?"

## What you need

The city or town and the house or property ID or owner name. The user must be able to log in or enter the ID themselves.

## Steps

1. Ask which city or town. House tax runs on each city's own portal; there is no single verified UP portal.
2. Open https://nnnuttarpradesh.in/ and look for the link to the user's nagar nigam or nagar palika, or the tax service in it.
3. Find the property tax or house tax page. Enter the property ID or search by owner name as the user gives it.
4. Read the dues, the year, any rebate or penalty shown, and the last payment date. Do not work out the amount yourself; read what the portal shows.
5. If a captcha appears, ask the user to type it; never solve it yourself.
6. If an OTP is needed, ask the user to type it or send it in chat for this one use.
7. If the user wants to pay, show the amount and the payee, then follow the Approval section. The user enters any UPI or card PIN.
8. If no portal link works, say so and tell the user to ask the local nagar nigam office. If the site is down or looks different from these steps, say so, do not guess, and give the linked page so the user can retry later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language. First line: amount due and year. Then the due date or penalty if shown, then the next action.

## Sources

https://nnnuttarpradesh.in/
