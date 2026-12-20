---
name: in-cg-paddy-payment
description: Track paddy procurement payment and bonus in Chhattisgarh for a farmer (dhan ka paisa, paddy payment, dhan bonus, khadya portal).
homepage: https://khadya.cg.nic.in/
metadata:
  {
    "openclaw": { "emoji": "💰", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["farmers"],
        "evidence": "https://khadya.cg.nic.in/",
        "checked": "2026-12-19",
      },
  }
---

# CG paddy payment and bonus

## When to use

- "dhan ka paisa"
- "Mera dhan ka bhugtan kab aayega"
- "Check my paddy bonus status"

## What you need

Farmer registration number or name, district and the society, and the season. Ask for what is missing.

## Steps

1. Open https://khadya.cg.nic.in/ and find the farmer payment or procurement status link.
2. Enter the registration number or farmer details as asked; the user types any captcha or OTP.
3. Read quantity sold, amount, payment date and bonus line if shown.
4. If payment is pending, read the status and tell the user to ask the procurement society named on the page.
5. If a captcha appears, ask the user to type it or send it in chat for this one use. If the page is down, shows an error or has changed from these steps, say so, do not guess, and point the user to the linked official page to try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or OTPs, in memory or files; show only the last four digits back.
Keep only what the user agrees to for reminders.

## Reply

Reply in the user's language, short: paid or pending and amount first, then date, then next action.

## Sources

https://khadya.cg.nic.in/
