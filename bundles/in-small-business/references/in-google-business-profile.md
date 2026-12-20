---
name: in-google-business-profile
description: List a shop on Google Maps with hours, photos and phone number via Google Business Profile (Google Maps, shop listing, near me).
homepage: https://business.google.com/
metadata:
  {
    "openclaw": {
      "emoji": "📍",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "small-business",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "clinics",
        "kirana",
        "salons",
        "shopkeepers"
      ],
      "evidence": "https://business.google.com/",
      "checked": "2026-12-19"
    }
  }
---

# Google Business Profile listing

## When to use

- "Google Maps par dukaan daalni hai"
- "Add my salon timings on Google"
- "List my clinic on Google Maps"

## What you need

Shop name, full address, category, phone, opening hours, a few photos and the user's Google account. The user signs in themselves.

## Steps

1. Open https://business.google.com/ in the OpenClaw browser and let the user sign in to their Google account; stop at any OTP or captcha for the user.
2. Search for the shop first, to avoid a duplicate listing; if one exists, guide the user to claim it instead.
3. Enter name, category, address, service area if any, phone and website, and opening hours exactly as the user confirmed them.
4. Add photos the user chose; tell the user Google may ask for verification and they must complete it.
5. Do not post offers or reviews on the user's behalf.
6. If the page has changed, say so and follow the on-screen prompts or the help link on the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's identity or business papers after the task.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: whether the listing is created, claimed or waiting for verification. Then the next action.

## Sources

https://business.google.com/
