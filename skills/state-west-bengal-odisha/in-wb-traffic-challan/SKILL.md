---
name: in-wb-traffic-challan
description: Look up Kolkata and West Bengal e-challans by vehicle number and explain how to pay (e-challan, traffic fine, gari challan, Kolkata Police).
homepage: https://echallan.parivahan.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚦", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["bn", "hi", "en"],
        "users": ["drivers", "vehicle owners"],
        "evidence": "https://kolkatatrafficpolice.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Traffic challan lookup

## When to use

- "gari challan check"
- "Meri gaadi ka challan check karo"
- "Do I have any pending traffic fine on WB02 ...?"

## What you need

The vehicle number, and for some pages the last digits of the chassis or engine number. Ask for what the page needs.

## Steps

1. Open https://kolkatatrafficpolice.gov.in in the OpenClaw browser and find the e-challan check.
2. If it does not return a result, use https://echallan.parivahan.gov.in with the vehicle number.
3. If a captcha or OTP appears, stop and ask the user to enter it. If the site is down, times out or looks different from these steps, say so, do not guess, and send the user to the linked official page to check.
4. Read each challan: number, date, place, offence, amount and status. List them.
5. Do not say a challan is wrong or can be waived. Tell the user to contest through the official page or the traffic office.
6. To pay, follow the Approval section and let the user finish on the payment page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: number of pending challans and the total. Then each one briefly and the pay link. Reply in the user's language.

## Sources

https://kolkatatrafficpolice.gov.in
https://echallan.parivahan.gov.in
