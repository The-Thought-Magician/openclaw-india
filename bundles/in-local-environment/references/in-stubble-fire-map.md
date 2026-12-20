---
name: in-stubble-fire-map
description: Show active fire points near a district from NASA FIRMS and relate them to local AQI (parali, stubble burning, fire map, Punjab).
homepage: https://cpcb.nic.in/
metadata:
  {
    "openclaw": {
      "emoji": "🔥"
    },
    "india": {
      "area": "local-environment",
      "access": "public_page",
      "languages": [
        "hi",
        "en",
        "pa"
      ],
      "users": [
        "farmers",
        "journalists",
        "ncr residents"
      ],
      "evidence": "https://firms.modaps.eosdis.nasa.gov/api/",
      "checked": "2026-12-19"
    }
  }
---

# Stubble burning fire map

## When to use

- "Punjab me parali kitni jal rahi hai"
- "Show active fires near Ludhiana today"
- "How many stubble fires in Haryana this week?"

## What you need

The district or state, and the time window (24 hours up to a few days). A free FIRMS map key is needed; ask the user for it if you have none.

## Steps

1. Read the API page https://firms.modaps.eosdis.nasa.gov/api/ with `web_fetch` for the area request format. It needs a map key; the page does not show how to get one, so ask the user to get a free key on the NASA FIRMS site.
2. Request fire detections for a box around the district for the window the user asked for, and use the parameters as the page documents them.
3. Count points and note the satellite and the detection time. Say that one point is a thermal detection, not a confirmed stubble fire.
4. For AQI, ask the user to check the CPCB page https://cpcb.nic.in/ or send an AQI number, and say smoke effects also depend on wind.
5. If no key is given, or the call fails, say so, and give the page link.

## Privacy

Do not keep names, phone numbers, addresses or exact location after the task.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language. First line: number of detections in the district and the window. Then the AQI note.

## Sources

https://firms.modaps.eosdis.nasa.gov/api/
https://cpcb.nic.in/
