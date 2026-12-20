---
name: in-udyam-update
description: Update turnover, investment, NIC codes, address or bank details on an existing Udyam record, including annual return (Udyam update, NIC code, turnover).
homepage: https://udyamregistration.gov.in/
metadata:
  {
    "openclaw": { "emoji": "✏️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "small-business",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["manufacturers", "shopkeepers"],
        "evidence": "https://udyamregistration.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Update Udyam details

## When to use

- "Udyam me turnover update karna hai"
- "mera NIC code change karo"
- "I moved my shop, how do I change the address on Udyam?"

## What you need

The Udyam number, the registered mobile for OTP, and what to change with the new value (turnover, investment, NIC code, address, bank).
Ask for any missing item.

## Steps

1. Open https://udyamregistration.gov.in/ in the OpenClaw browser on the user's machine and go to the Update Udyam Registration option. If the page has changed, read the menu and pick the closest option; if the site is down, say so.
2. Enter the Udyam number. The user types the OTP and captcha.
3. Open the section the user wants changed. Show the current value and the new value side by side in chat.
4. For the annual return of turnover, enter the figures the user confirmed for the year the page asks. Do not estimate.
5. Stop at the review step and wait for approval.
6. After submission, tell the user to download the updated certificate with the `in-udyam-certificate-download` skill.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep OTP, PAN or bank details. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language. First line: what will change, old value to new value. Then the next action.

## Sources

https://udyamregistration.gov.in/
