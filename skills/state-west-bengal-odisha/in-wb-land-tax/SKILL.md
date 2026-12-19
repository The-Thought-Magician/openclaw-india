---
name: in-wb-land-tax
description: Look up and pay West Bengal land revenue (khajna) dues and set a due-date reminder (khajna, land tax, banglarbhumi, LRC).
homepage: https://banglarbhumi.gov.in
metadata:
  {
    "openclaw": { "emoji": "🌾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["bn", "hi", "en"],
        "users": ["farmers", "landowners"],
        "evidence": "https://banglarbhumi.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Pay land revenue (khajna)

## When to use

- "khajna dite chai"
- "Mera khajna kitna baaki hai?"
- "Set a reminder before my land revenue is due"

## What you need

The user's Banglarbhumi login (or mobile number for OTP) and the plot details: district, block, mouza, khatian and plot number. Ask for any that are missing.

## Steps

1. Open https://banglarbhumi.gov.in in the OpenClaw browser and ask the user to sign in themselves.
2. Go to the online khajna (land revenue) payment service. Choose district, block, mouza, then enter the khatian or plot number.
3. Read the dues shown: years, amount, and any interest. Show them to the user.
4. If a captcha or OTP appears, stop and ask the user to enter it. If the site is down, times out or looks different from these steps, say so, do not guess, and send the user to the linked official page to check.
5. If the user wants to pay, follow the Approval section and let the user finish the payment on the gateway page.
6. Offer a reminder before the next due date only after you confirm the date on the portal. Create it only after the user says yes.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: amount due and for which years. Then the next action: pay now or set a reminder. Reply in the user's language.

## Sources

https://banglarbhumi.gov.in
