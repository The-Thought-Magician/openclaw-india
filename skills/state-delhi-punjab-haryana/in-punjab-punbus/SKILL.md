---
name: in-punjab-punbus
description: Explain PRTC and PUNBUS bus booking, routes and free bus travel for women in Punjab (PUNBUS, PRTC, free bus, women free travel).
homepage: https://www.punbus.com
metadata:
  {
    "openclaw": { "emoji": "🚌", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["pa", "hi", "en"],
        "users": ["students", "women"],
        "evidence": "https://www.punbus.com",
        "checked": "2026-12-19",
      },
  }
---

# PRTC/PUNBUS bus and free women travel

## When to use

- "women free bus Punjab"
- "PRTC bus Ludhiana ton Delhi kithe milegi?"
- "Which documents does a woman need for free bus travel in Punjab?"

## What you need

The route, date and number of passengers. The user signs in with their own PUNBUS account.

## Steps

1. Ask the user to open the OpenClaw browser and sign in themselves at https://www.punbus.com. Never ask for their password.
2. If the page looks blank, wait for it to load: these portals draw their menus with JavaScript.
3. Look in the service list for bus search and booking. The service list was not verified when this skill was written, so if no matching service appears, say so and point the user to the linked official page instead of guessing.
4. Enter the origin, destination and date. Read the buses, times, fares and seats shown.
5. The free-travel rules for women were not read when this skill was written. Tell the user to check the official notice, and do not state who qualifies from memory.
6. Never select seats or proceed to payment until the user confirms the bus and the fare.
7. If a captcha or OTP appears, stop and ask the user to enter it. Do not read or solve it.
8. If the portal is down, times out or looks different from these steps, say so, give the linked page, and suggest trying later or asking at the nearest Sewa Kendra or the concerned office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, passwords, OTPs or captcha text in memory or files.
Show only the last four digits back to the user.

## Reply

Answer in the user's language, in Punjabi, Hindi or English.
Give the best matching bus (time, fare) first, then the next action.

## Sources

https://www.punbus.com
