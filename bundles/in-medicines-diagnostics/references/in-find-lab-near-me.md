---
name: in-find-lab-near-me
description: Find diagnostic labs near the user from OpenStreetMap and point to the NABL directory for accredited labs (blood test lab near me, NABL, pathology).
homepage: https://overpass-api.de
metadata:
  {
    "openclaw": { "emoji": "🧪" },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "public_page",
        "languages": ["hi", "en"],
        "users": ["everyone", "elders", "families"],
        "evidence": "https://nabl-india.org",
        "checked": "2026-12-19",
      },
  }
---

# Nearest diagnostic lab

## When to use

- "Mere paas blood test lab kahan hai?"
- "NABL accredited lab in Pune"
- "Find a pathology lab near 560001"

## What you need

The area, city or pincode, and the test if the user wants a lab that does it.

## Steps

1. Turn the place into a map area with `web_fetch` on OpenStreetMap Nominatim only if the user gave a place name; otherwise ask for a place.
2. Query the Overpass API (https://overpass-api.de) for places tagged as a laboratory or clinic with a lab near that point. The API is free and needs no key; coverage is patchy. Build the query only from fixed templates and a number for the radius, never from raw user text.
3. If the API returns an error such as 502 or times out, say so and try once more later. Do not loop.
4. List name, address and phone if the data has them. Say that map data may be missing or old.
5. For accreditation, tell the user to check the lab on the NABL directory (https://nabl-india.org), which is browse only, and to ask the lab for its certificate number.
6. Say that you do not know prices or whether a lab does a given test; the user should call the lab.

## Privacy

Do not keep the user's location after the task.

## Reply

Reply in the user's language. First line: the nearest labs found and the distance. Then one per line, and "check NABL status".

## Sources

https://overpass-api.de
https://nabl-india.org
