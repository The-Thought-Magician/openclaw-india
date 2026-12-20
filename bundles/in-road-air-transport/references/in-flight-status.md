---
name: in-flight-status
description: Check live flight status, delay and gate from a flight number (flight on time, 6E 204 status, delayed flight, gate, AirSewa).
homepage: https://www.newdelhiairport.in
metadata:
  {
    "openclaw": { "emoji": "🛫", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "families", "salaried"],
        "evidence": "https://airsewa.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Check flight status and delay

## When to use

- "6E 204 on time hai?"
- "Is my flight delayed?"
- "Meri flight ka gate kaunsa hai?"

## What you need

The flight number and date, or the booking text that has them.
No login is needed.

## Steps

1. Read the flight number, date and airport from the ticket or the user's message. If the airline is unclear, ask.
2. Open the airport's flight status page (for Delhi, https://www.newdelhiairport.in) or the airline's flight status page in the OpenClaw browser. https://www.flightradar24.com can show a live position. There is no free official API.
3. Read the scheduled and expected time, status (on time, delayed, cancelled, boarding), terminal and gate if shown. Say which page the information came from and its update time.
4. If the flight is delayed or cancelled, tell the user and offer `in-flight-delay-compensation`. Remind them to check the airline's own messages.
5. If you cannot find the flight, say so and tell the user to check the airline's page or the AirSewa site (https://airsewa.gov.in). If the page is down, has changed, or does not show what you need, say so, link the official page and ask the user to check it there. Do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep booking references after the answer.

## Reply

Answer in the user's language, short.
First line: status, expected time and gate. Then what to do next.

## Sources

https://www.newdelhiairport.in
https://www.flightradar24.com
https://airsewa.gov.in/
