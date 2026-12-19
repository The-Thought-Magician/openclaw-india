---
name: in-cg-bill-pay
description: Check pending electricity dues for a Chhattisgarh CSPDCL consumer number on the portal (bijli bill baki, CSPDCL bill, consumer number, bill due).
homepage: https://cspdcl.co.in/
metadata:
  {
    "openclaw": { "emoji": "🔌", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["households"],
        "evidence": "https://cspdcl.co.in/",
        "checked": "2026-12-19",
      },
  }
---

# Check CSPDCL dues

## When to use

- "bijli bill baki hai kya"
- "Check my CSPDCL dues"
- "mera bijli bill kitna hai"

## What you need

The CSPDCL consumer number (or the old bill). Ask for it if missing.

## Steps

1. Open https://cspdcl.co.in/ and find the bill view or bill payment link. There is no documented open API; use the browser.
2. Enter the consumer number in the field the page asks for and read the bill amount, due date and any arrears shown.
3. Do not pay. If the user wants to pay, show the amount and the page, and let the user complete payment on their own.
4. If the lookup fails, ask the user to check the number against the printed bill.
5. If a captcha appears, ask the user to type it or send it in chat for this one use. If the page is down, shows an error or has changed from these steps, say so, do not guess, and point the user to the linked official page to try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or OTPs, in memory or files; show only the last four digits back.
Keep only what the user agrees to for reminders.

## Reply

Reply in the user's language, short: amount due and due date first, then arrears, then how to pay.

## Sources

https://cspdcl.co.in/
