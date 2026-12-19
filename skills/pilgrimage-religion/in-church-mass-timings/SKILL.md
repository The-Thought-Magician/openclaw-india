---
name: in-church-mass-timings
description: Find church locations and point to mass or service times for a parish or diocese in India (Sunday mass, church near me, Kerala, Goa).
homepage: https://overpass-api.de
metadata:
  {
    "openclaw": { "emoji": "⛪" },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "public_page",
        "languages": ["en", "ml", "ta"],
        "users": ["christians", "travellers"],
        "evidence": "https://www.cbci.in",
        "checked": "2026-12-19",
      },
  }
---

# Find mass timings near me

## When to use

- "Sunday mass timing near me"
- "Paas me church kahan hai, mass kab hota hai?"
- "ഇവിടെ അടുത്തുള്ള പള്ളിയിൽ കുർബാന സമയം"

## What you need

The town or area, the denomination (Catholic, Syro-Malabar, CSI, other) and the day. No login is needed.

## Steps

1. Find church locations with the Overpass API at https://overpass-api.de, using `web_fetch` with a query for places of worship with the Christian religion tag near the user's area. Build the query from a fixed template and put the place name in as plain text only. Coverage varies.
2. Mass times are not reliable in OpenStreetMap. Do not state timings from it.
3. For times, point the user to the diocese or parish site, found from the Catholic Bishops' Conference of India site https://www.cbci.in or the church's own page, and read the times only from there.
4. If no timings are published, say so and suggest calling the parish office; do not guess times.
5. If the page is down, shows an error or looks different from this description, say so, give the link and ask the user to check the official page.

## Privacy

Do not keep the user's location after the answer.

## Reply

Answer in the user's language.
First line: the nearest churches found, or that no timing source was found. Then the times read from the parish page with the page link, and the day they apply to.

## Sources

https://www.cbci.in
https://overpass-api.de
