---
name: in-cg-vehicle-tax
description: Check Chhattisgarh road tax and permit details on the CG transport site (gaadi ka tax CG, road tax, vehicle permit, RTO Chhattisgarh)
homepage: https://cgtransport.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🚗", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["vehicle-owners"],
        "evidence": "https://cgtransport.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Chhattisgarh vehicle tax and permit

## When to use

- "gaadi ka tax CG"
- "meri gaadi ka road tax kab tak bhara hai"
- "Check road tax of my Chhattisgarh vehicle"

## What you need

The vehicle registration number. The last digits of chassis or engine number if the page asks. Ask for what is missing.

## Steps

1. Open https://cgtransport.gov.in/ in the OpenClaw browser and find the tax or vehicle services link.
2. Enter the registration number as the page asks.
3. Read the tax paid up to date, any tax due and the permit validity if shown.
4. If the page does not show tax for that vehicle type, tell the user to ask the RTO named on the portal.
5. To pay, send the user to the official page; do not enter payment details.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser or send it in chat for this one use; never guess it.
7. If the page is down, slow or looks different from these steps, do not retry in a loop: tell the user, give the link, and suggest trying later or checking the linked official page.
8. Never invent a fee, deadline or helpline number; if the page does not show it, say to check the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or login details, in memory or files; show only the last four digits back.
Keep only what the user agrees to for a reminder.

## Reply

Answer in the user's language, short.
First line: the key fact (status, amount, date or result), then the next action.
Say when the answer comes from a page you could not open or read.

## Sources

https://cgtransport.gov.in/
