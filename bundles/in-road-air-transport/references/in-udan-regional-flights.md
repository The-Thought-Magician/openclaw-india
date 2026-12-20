---
name: in-udan-regional-flights
description: Find subsidised UDAN regional flight routes from small-town airports (UDAN, regional connectivity, small airport flight, hamare shehar se flight).
homepage: https://www.udan.gov.in/
metadata:
  {
    "openclaw": { "emoji": "✈️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "rural", "small traders"],
        "evidence": "https://www.udan.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Find UDAN regional flights

## When to use

- "Hamare shehar se flight hai kya"
- "Is there a UDAN flight from Hubballi?"
- "UDAN ki sasti flight kahan se kahan jaati hai"

## What you need

The user's town or nearest airport, and where they want to go.
No login is needed.

## Steps

1. Open https://www.udan.gov.in/ and look for the route list or the operating routes page. The site could not be reached on the last check, so it may be down.
2. Find routes that start or end at the user's town or airport. Read the route, the airline and the days, as the page shows them.
3. If the site is down or has changed, say so and give the link; do not name routes from memory.
4. Fares and schedules change, so tell the user to check the airline's own booking site for the current fare.
5. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves.
6. If the page is down, has changed or does not match these steps, say so, give the link and ask the user to check it.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's town or travel plan after the reply.

## Reply

Say whether a UDAN route exists from that town, then give the route and airline.
If none, say that and suggest the nearest airport if the page shows one.

## Sources

https://www.udan.gov.in/
