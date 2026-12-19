---
name: in-chardham-slot-status
description: Check if Char Dham registration is open or paused for a date and read weather or landslide road closures (yatra status, highway band, mausam).
homepage: https://registrationandtouristcare.uk.gov.in
metadata:
  {
    "openclaw": { "emoji": "🛣️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["drivers", "pilgrims"],
        "evidence": "https://www.theweek.in/news/india/2025/06/24/char-dham-yatra-breaks-records-with-unprecedented-number-of-pilgrims.amp.html",
        "checked": "2026-12-19",
      },
  }
---

# Char Dham route and registration status

## When to use

- "Kedarnath yatra aaj chal rahi hai?"
- "Badrinath highway khula hai?"
- "Is Char Dham registration open for next week?"

## What you need

The dham or route, and the date. No login is needed to read the public status.

## Steps

1. Open https://registrationandtouristcare.uk.gov.in in the OpenClaw browser and read the public status or notices: registration open or paused, and any yatra halt, with their dates.
2. For road and weather, look for Uttarakhand Police and IMD bulletins linked from official pages or given by the user. Do not use social media posts as a source.
3. Answer for the asked dham and date: open, paused or halted, the reason and the notice time.
4. If there is no current notice, say you found none and that it is not proof the route is open.
5. There is no API. If the page is down or changed, link it and tell the user to check it before travelling.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Nothing personal is needed; do not store anything.

## Reply

Answer in the user's language.
First line: running, halted or paused, with the notice time. Then the reason and a suggestion to re-check before leaving, since status changes quickly.

## Sources

https://registrationandtouristcare.uk.gov.in
