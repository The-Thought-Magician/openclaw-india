---
name: in-chardham-gmvn-stay
description: Help book a GMVN tourist rest-house on the Char Dham route once the current GMVN booking page is found (Garhwal Mandal Vikas Nigam, GMVN room).
homepage: https://registrationandtouristcare.uk.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏨", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["families", "pilgrims"],
        "evidence": "https://www.theweek.in/news/india/2025/06/24/char-dham-yatra-breaks-records-with-unprecedented-number-of-pilgrims.amp.html",
        "checked": "2026-12-19",
      },
  }
---

# Book GMVN Char Dham stay

## When to use

- "Guptkashi me GMVN room book karo"
- "GMVN rest house booking kaise hoti hai"
- "Book a GMVN room at Badrinath for 3 nights"

## What you need

Place, check-in and check-out dates, number of guests and rooms. The user must be logged in themselves on the booking site.

## Steps

1. The old address https://gmvnl.in returned HTTP 410 (gone) on 2026-12-19, so do not use it. Do not guess a new address.
2. Open https://registrationandtouristcare.uk.gov.in in the OpenClaw browser and look for a link to Garhwal Mandal Vikas Nigam (GMVN) booking. Use only a link found on an official Uttarakhand government page.
3. If no link is found, tell the user the current GMVN booking page could not be confirmed and to check the official Uttarakhand Tourism site or the GMVN office.
4. If a booking page is found, enter the place, dates and guests the user gave, and read the room types, rates and cancellation terms from the page. Stop at the guest-details and payment pages.
5. If a captcha appears, ask the user to type it; do not try to solve it. Wait for the user to complete login and OTP.
6. If the page is down, shows an error or looks different from this description, say so, give the link and ask the user to check the official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, passport, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language.
First line: found a GMVN booking page or not. Then the rooms and rates read from the page, and what the user must confirm. Never quote a rate from memory.

## Sources

https://registrationandtouristcare.uk.gov.in
