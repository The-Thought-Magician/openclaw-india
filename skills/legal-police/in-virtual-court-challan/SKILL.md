---
name: in-virtual-court-challan
description: Check a traffic challan by vehicle number on the Parivahan e-challan site and see virtual court options (challan, e-challan, traffic fine, vcourts).
homepage: https://echallan.parivahan.gov.in/index/accused-challan
metadata:
  {
    "openclaw": { "emoji": "🚦", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "legal-police",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["drivers", "gig-workers", "two-wheeler-owners"],
        "evidence": "https://vcourts.gov.in/virtualcourt/",
        "checked": "2026-12-19",
      },
  }
---

# Traffic challan virtual court

## When to use

- "Mera challan check karo gaadi number MH12AB1234"
- "Do I have any pending traffic challan?"

## What you need

The vehicle number, or the challan number or driving licence number. The user pays and enters any OTP or captcha.

## Steps

1. Open https://echallan.parivahan.gov.in/index/accused-challan in the OpenClaw browser and enter the vehicle number (or challan or licence number). Ask the user to type the captcha.
2. Read each challan: number, date, offence, amount and whether it is pending, paid or in a court.
3. Challans sent to the virtual court are on https://vcourts.gov.in/virtualcourt/ (captcha). Check it with the same number if the e-challan page says so.
4. If the user wants to pay, the user pays on the portal; do not enter any PIN. If the user thinks the challan is wrong, tell them to contest it through the portal or the court named on it.
5. If the page is down or has changed, tell the user to check the link later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Keep case details only for this task and do not save them to memory or files.

## Reply

Reply in the user's language, short, with the key fact first, then the next action.
First line: number of pending challans and the total amount. Then each one briefly and the next step.

## Sources

https://echallan.parivahan.gov.in/index/accused-challan
https://vcourts.gov.in/virtualcourt/
