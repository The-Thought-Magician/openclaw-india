---
name: in-cg-property-tax
description: Check property tax dues for a Chhattisgarh urban local body on the urban development portal (CG sampatti kar, property tax, nagar nigam)
homepage: https://urdc.cgstate.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🏠", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["homeowners"],
        "evidence": "https://mpurban.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Chhattisgarh property tax dues

## When to use

- "sampatti kar CG"
- "mere ghar ka property tax kitna baki hai Raipur me"
- "Check my property tax due in Chhattisgarh"

## What you need

City or nagar nigam name, plus the property ID, or owner name and ward or address, whichever the portal asks for.

## Steps

1. Open https://urdc.cgstate.gov.in/ in the OpenClaw browser and find the property tax or citizen services link for the user's city.
2. Enter the property ID, or owner name and ward, as the portal asks.
3. Read the owner name, the tax year, the amount due and any penalty or rebate shown, and the last date if shown.
4. If the portal shows several properties or years, list each on its own line.
5. To pay, tell the user to use the official page; do not enter payment details.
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

https://urdc.cgstate.gov.in/
https://mpurban.gov.in/
