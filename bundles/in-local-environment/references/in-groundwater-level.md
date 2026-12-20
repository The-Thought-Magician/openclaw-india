---
name: in-groundwater-level
description: Show the groundwater level trend for a block and guide borewell depth decisions (borewell depth, bhujal, India-WRIS, CGWB, water table)
homepage: https://indiawris.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🪣" },
    "india":
      {
        "area": "local-environment",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["farmers", "homeowners"],
        "evidence": "https://indiawris.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Groundwater and borewell depth

## When to use

- "borewell kitni depth par milega?"
- "Groundwater level in my block, is it falling?"
- "Naya borewell karwana hai, kya dekhna chahiye?"

## What you need

The state, district and block or village, and any local well depth data the user has.
If the user has a groundwater report, ask them to send it.

## Steps

1. Ask for the block or village.
2. Open India-WRIS https://indiawris.gov.in/ and look for the groundwater level section. It had no formal API and was unreachable at the last check, so if it fails ask the user to send a screenshot or report.
3. Read the depth to water level, the season and the trend over the years for the nearest station.
4. Explain what the trend means: a falling level means deeper wells are needed and neighbours' bores matter. Do not state a drilling depth for a plot; say a hydrogeologist or the local groundwater office decides.
5. Suggest asking the state groundwater department about permission rules and checking neighbours' bore depths.
6. If the page is down, say to check the linked official page later.

## Privacy

Do not keep the user's plot address after the answer.

## Reply

Reply in the user's language.
First line: nearest station level and whether the trend is falling or rising.
Then the advice and the source link.

## Sources

https://indiawris.gov.in/
