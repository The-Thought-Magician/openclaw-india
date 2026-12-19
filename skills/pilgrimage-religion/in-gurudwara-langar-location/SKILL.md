---
name: in-gurudwara-langar-location
description: Find the nearest gurudwara and where langar may be served using OpenStreetMap data (paas me gurudwara, langar timing, Sikh temple).
homepage: https://overpass-api.de
metadata:
  {
    "openclaw": { "emoji": "🍛" },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "public_page",
        "languages": ["pa", "hi", "en"],
        "users": ["travellers", "sikhs"],
        "evidence": "https://overpass-api.de",
        "checked": "2026-12-19",
      },
  }
---

# Find nearest gurudwara and langar

## When to use

- "Paas me gurudwara kahan hai"
- "Nearest gurudwara with langar"
- "ਨੇੜੇ ਗੁਰਦੁਆਰਾ ਕਿੱਥੇ ਹੈ"

## What you need

The user's town or area, or coordinates they agree to share. No login is needed.

## Steps

1. Use the OpenStreetMap Overpass API at https://overpass-api.de via `web_fetch`. Ask for places of worship with the Sikh religion tag near the user's area, using a fixed query template with the place or coordinates inserted as plain text.
2. List up to five results with name and distance if coordinates are known. Coverage of gurudwara tags varies, so say if results look thin.
3. OpenStreetMap seldom has langar timings. Do not state timings; say langar is usually served at the gurudwara but the user should confirm locally.
4. The API is free and rate-limited; make one request per question and do not retry in a loop.
5. If the API fails or returns nothing, say so and suggest a map app search.

## Privacy

Do not keep the user's location after the answer.

## Reply

Answer in the user's language.
First line: the nearest gurudwara and distance. Then two or three more and a note that langar timings must be confirmed.

## Sources

https://overpass-api.de
