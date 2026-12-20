---
name: in-police-station-locator
description: Find the nearest police station from a place name and the district cyber cell contact (police station near me, cyber cell, thana, FIR)
homepage: https://cybercrime.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚓" },
    "india":
      {
        "area": "scams-safety",
        "access": "public_page",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/oct/doc2025108661001.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Find nearest police station and cyber cell

## When to use

- "Mere paas police station kahan hai"
- "District cyber cell number"
- "Nearest police station to Andheri station"

## What you need

The user's area, landmark or pin code (not an exact home address unless they choose to share it), and the district for the cyber cell.

## Steps

1. If the user gives no place, ask for a locality, landmark or pin code. Do not ask for the home address.
2. Geocode the place with OpenStreetMap Nominatim only if it is available; otherwise ask the user for a latitude and longitude from their phone map.
3. Query the OpenStreetMap Overpass API at https://overpass-api.de with `web_fetch`, asking for objects tagged amenity=police within about 3 km of the point. It is free, needs no key and is rate-limited, so make one request and do not retry in a loop. Build the query only from the place coordinates, never from raw user text.
4. List the nearest 3 results with name and distance, and a map link if the data has coordinates. OpenStreetMap data can be old or incomplete; tell the user to confirm with a call or the map app.
5. For the district cyber cell, open https://cybercrime.gov.in and its 'Contact Us' page, find the user's state and district, and read out what is listed. If the page is down or the district is missing, say so and link the page.
6. In an emergency tell the user to call 112 instead of searching. For online fraud, 1930 is the helpline; see the `in-report-1930-guide` skill.
7. If Overpass is slow or returns nothing, say so and suggest the maps app on the phone.

## Privacy

Do not keep the user's location after answering.
Never store full Aadhaar, PAN, bank account or card numbers, OTPs or PINs in memory or files; show only the last four digits back.

## Reply

List up to 3 stations (name, distance), then the cyber cell contact if found, then one next action.
Reply in the user's language (Hindi, Hinglish or English), short, with the key fact first, then the next action.

## Sources

https://overpass-api.de
https://cybercrime.gov.in
https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/oct/doc2025108661001.pdf
