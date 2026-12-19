---
name: in-earthquake-latest
description: Report the latest earthquake near you (magnitude, epicentre, time) from open data and safety steps (bhukamp, earthquake today, tremor, USGS, NCS)
homepage: https://earthquake.usgs.gov/fdsnws/event/1/
metadata:
  {
    "openclaw": { "emoji": "🌍" },
    "india":
      {
        "area": "local-environment",
        "access": "public_page",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://riseq.seismo.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Earthquake just happened

## When to use

- "abhi bhukamp aaya kya?"
- "earthquake today Delhi"
- "Did an earthquake just hit Assam?"

## What you need

The place the user felt it, or the city. If missing, ask for the city.

## Steps

1. Get the coordinates of the place.
2. Query the USGS FDSN event API (open, no key): https://earthquake.usgs.gov/fdsnws/event/1/query with format=geojson, latitude, longitude, maxradiuskm (for example 500), orderby=time, limit=10 and a starttime of the last day.
3. Read each event's magnitude, place, time (convert to IST) and depth, and say the distance from the user.
4. Also point the user to the National Center for Seismology list at https://riseq.seismo.gov.in/, which shows the latest events but has no feed or API.
5. USGS may miss small events and can lag NCS; say so if nothing is found and suggest checking the NCS page.
6. Give short safety steps: drop, cover, hold on, stay away from windows, expect aftershocks. See `in-earthquake-safety`.
7. If people are hurt or trapped, tell the user to call 112.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's location.

## Reply

Answer in the user's language, short, key fact first.
First line: magnitude, place, time (IST), distance. Then safety steps and the NCS link.

## Sources

https://earthquake.usgs.gov/fdsnws/event/1/
https://riseq.seismo.gov.in/
