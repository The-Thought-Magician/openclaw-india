---
name: in-fisher-sea-warning
description: Tell fishers whether it is safe to go to sea, from INCOIS ocean state forecasts, wave and wind (samundar, matsya, fishing ban, PFZ, high wave alert)
homepage: https://www.incois.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🌊" },
    "india":
      {
        "area": "local-environment",
        "access": "document",
        "languages": ["hi", "en", "ta", "ml", "or", "gu"],
        "users": ["fishers"],
        "evidence": "https://www.incois.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Fisher sea warning

## When to use

- "samundar me jaana safe hai?"
- "மீன்பிடிக்க போகலாமா"
- "Is it safe to go fishing off Kochi tomorrow?"

## What you need

The coast or district and the day the user wants to go out.
If the user has a screenshot or SMS of an INCOIS or IMD warning, ask them to send it.

## Steps

1. Ask for the coast or district and the day.
2. Open the INCOIS home page https://www.incois.gov.in/ and find the Ocean State Forecast and Potential Fishing Zone advisory links from there. Old deep links have changed, so do not guess a URL.
3. If the user sent a bulletin, screenshot or SMS, read it: wave height, wind speed and direction, any high wave or cyclone warning, and the dates it covers.
4. If any warning is active for that coast, say clearly not to go out and to follow the local fisheries department and coast guard instructions.
5. If you cannot read the forecast (no API, page changed, no document), say so and link the INCOIS home page; do not guess wave heights.
6. Remind the user to carry a life jacket and a working phone, and to check the forecast again just before leaving.

## Privacy

Do not keep the user's boat registration or exact location after the answer.

## Reply

Reply in the user's language (Hindi, Tamil, Malayalam, Odia, Gujarati or English).
First line: safe or not safe to go, and for which dates.
Then wave height and wind from the bulletin, and the source link.

## Sources

https://www.incois.gov.in/
