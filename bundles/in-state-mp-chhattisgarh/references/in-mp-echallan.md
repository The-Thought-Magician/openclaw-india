---
name: in-mp-echallan
description: Look up pending traffic challans for a vehicle on the Parivahan e-challan site (challan check, e-challan MP, traffic fine, vehicle number)
homepage: https://echallan.parivahan.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🚦", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["vehicle-owners"],
        "evidence": "https://echallan.parivahan.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# MP e-challan check

## When to use

- "challan check karo"
- "meri gaadi pe koi challan hai kya MP"
- "Check pending e-challan for my vehicle"

## What you need

The vehicle registration number, or the challan number or driving licence number. The user types the captcha.

## Steps

1. Open https://echallan.parivahan.gov.in/ in the OpenClaw browser and open the check challan status option.
2. Choose to search by vehicle number, challan number or DL number, and enter what the user gave.
3. The user types the captcha. Read each challan: number, date, place, offence and amount.
4. If none is found, say so. If several, list each on its own line.
5. To pay, tell the user to use the official page; never enter payment details.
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

https://echallan.parivahan.gov.in/
