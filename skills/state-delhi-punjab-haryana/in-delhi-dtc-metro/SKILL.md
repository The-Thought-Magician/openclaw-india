---
name: in-delhi-dtc-metro
description: Plan a Delhi trip by DTC bus or Delhi Metro and show fare and pass options (DMRC, DTC, metro fare, bus route, Delhi transit).
homepage: https://otd.delhi.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🚇"
    },
    "india": {
      "area": "state-delhi-punjab-haryana",
      "access": "public_page",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "commuters",
        "students"
      ],
      "evidence": "https://delhi.transportstack.in",
      "checked": "2026-12-19"
    }
  }
---

# Delhi bus and Metro route and fare

## When to use

- "Rohini se Saket metro"
- "Kaunsi bus Kashmere Gate se Dwarka jaati hai?"
- "What is the metro fare and pass option from Noida to Connaught Place?"

## What you need

The start point, the destination and the time of day.

## Steps

1. Try Delhi Open Transit Data at https://delhi.transportstack.in (also reachable from https://otd.delhi.gov.in). It is a JavaScript app, so fetch only what loads.
2. It is not confirmed whether an individual can get a free data key. If the app gives no route, say so and ask the user to check the official DMRC or DTC site; do not invent a route.
3. For a route, give the lines or bus numbers and interchange stations only as the source shows them.
4. Give a fare only if a source shows it. Never quote a fare from memory.
5. If the page is down or asks for a login, tell the user and stop.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Keep only what the user asks you to remember.

## Reply

Reply in the user's language, short, with the key fact first. First line: the route in short. Then the fare shown, if any, and pass options with the page to check.

## Sources

https://delhi.transportstack.in
https://otd.delhi.gov.in
