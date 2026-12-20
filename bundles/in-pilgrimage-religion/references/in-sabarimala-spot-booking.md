---
name: in-sabarimala-spot-booking
description: Tell pilgrims where Sabarimala spot booking is open at Nilakkal and Pamba and which ID is needed (spot booking, Nilakkal, Sabarimala darshan)
homepage: https://sabarimala.kerala.gov.in
metadata:
  {
    "openclaw": { "emoji": "🛕", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "browser_login",
        "languages": ["ml", "ta", "te", "en"],
        "users": ["devotees"],
        "evidence": "https://sabarimalaonline.org",
        "checked": "2026-12-19",
      },
  }
---

# Sabarimala spot booking centres

## When to use

- "Spot booking evide?"
- "Sabarimala spot booking kahan hota hai?"
- "What ID do I need for Sabarimala spot booking?"

## What you need

The travel date and whether the pilgrim has a virtual queue booking. Ask if missing.

## Steps

1. There is no API. Open https://sabarimala.kerala.gov.in and https://sabarimalaonline.org in the OpenClaw browser and read the latest notices on spot booking.
2. Report the centres (Nilakkal, Pamba or others) and the ID required exactly as the notice says, with the notice date. If no notice is found, say so; do not name centres or IDs from memory.
3. Remind the user that rules change in peak days, and to confirm at the official pages or with Kerala Police.
4. For online slots, use the `in-sabarimala-virtual-queue` skill.
5. If the site asks for a captcha or OTP, stop and ask the user to type it in the browser. If the site is down, slow or looks different from these steps, say so, give the official link and ask the user to check it there. Do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Do not keep ID numbers, phone numbers or booking details after the task unless the user asks for a reminder.

## Reply

Answer in the user's language, short, with the key fact first, then the next action. Say which official page you read, and say plainly when a page could not be read or a detail is unverified.

## Sources

https://sabarimala.kerala.gov.in
https://sabarimalaonline.org
