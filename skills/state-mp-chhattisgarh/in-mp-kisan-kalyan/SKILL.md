---
name: in-mp-kisan-kalyan
description: Check the MP state top-up payment alongside PM-Kisan on the farmer portal (kisan kalyan, PM-Kisan top-up, MP kisan, kist)
homepage: https://mpkrishi.mp.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🌱", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["farmers"],
        "evidence": "https://mpeuparjan.nic.in/",
        "checked": "2026-12-19",
      },
  }
---

# MP Mukhyamantri Kisan Kalyan Yojana

## When to use

- "kisan kalyan ki kist"
- "MP kisan kalyan yojana ka paisa aaya kya"
- "Check my Kisan Kalyan payment"

## What you need

The farmer's registration or Aadhaar-linked details the portal asks for, and the user's login. The user types them.

## Steps

1. Open https://mpkrishi.mp.gov.in/ (or https://mpfsts.mp.nic.in/ if that is where the user registered) in the OpenClaw browser. If the page shows a maintenance note or does not load, tell the user, do not guess, and suggest trying later or checking the linked official page.
2. Find the Kisan Kalyan, beneficiary or payment status option. If neither site shows it, say so and ask the user for the link they use.
3. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
4. Read the beneficiary status, instalment dates and amounts as the page shows them. Never guess an instalment date.
5. If the page layout has changed and you cannot find the item, describe what you see and point the user to the linked official page; do not click unrelated buttons.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language (Hindi or English).
State the status and last payment shown, then the next action. Say if the portal shows nothing.

## Sources

https://mpkrishi.mp.gov.in/
https://mpfsts.mp.nic.in/
https://mpeuparjan.nic.in/
