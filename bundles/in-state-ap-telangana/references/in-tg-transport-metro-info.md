---
name: in-tg-transport-metro-info
description: Hyderabad Metro route, fare, timings and QR ticket guide from the official L&T Metro pages (Hyderabad metro fare, Miyapur, LB Nagar, T Savaari).
homepage: https://www.ltmetro.com
metadata:
  {
    "openclaw": { "emoji": "🚇" },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "document",
        "languages": ["te", "en", "hi"],
        "users": ["commuters", "students"],
        "evidence": "https://www.ltmetro.com",
        "checked": "2026-12-19",
      },
  }
---

# Hyderabad Metro fare and route

## When to use

- "Miyapur to LB Nagar metro fare"
- "Metro ka time kya hai?"
- "మియాపూర్ నుంచి ఎల్‌బీ నగర్ మెట్రో ఛార్జీ ఎంత"

## What you need

The start and end stations, and the time of travel if asked.

## Steps

1. Open the static fare, route and timing pages linked from https://www.ltmetro.com with web_fetch. There is no public API.
2. Find the two stations, name the line and say how many stations lie between them if the page shows a route map or list.
3. Give the fare and the first and last train times only as the official page states them. If a fare table cannot be read, say so and link the page.
4. For tickets, explain that booking is through the T Savaari app and station counters as the official site describes; do not book anything.
5. If the user sends a ticket or a screenshot, read it and explain it.
6. If the site is down or changed, say so and link https://www.ltmetro.com.

## Privacy

Do not keep personal details from the user's documents or the portal pages after the answer.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits.

## Reply

Answer in the user's language, in Telugu, Hindi or English as they wrote.
Put the key fact first (status, amount, date or answer), then the next action.
Keep it short.

## Sources

https://www.ltmetro.com
