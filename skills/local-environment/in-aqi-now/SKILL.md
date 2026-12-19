---
name: in-aqi-now
description: Get the current AQI and category for an Indian city or area from CPCB and open sources (AQI now, Delhi AQI, hawa, pollution, PM2.5)
homepage: https://airquality.cpcb.gov.in/AQI_India/
metadata:
  {
    "openclaw": { "emoji": "🌬️" },
    "india":
      {
        "area": "local-environment",
        "access": "public_page",
        "languages": ["hi", "en"],
        "users": ["asthma patients", "everyone", "parents"],
        "evidence": "https://www.business-standard.com/india-news/delhi-pollution-crisis-cpcb-s-sameer-app-goes-silent-no-aqi-updates-125111001707_1.html",
        "checked": "2026-12-19",
      },
  }
---

# AQI now

## When to use

- "Delhi ka AQI kya hai?"
- "mere area ki hawa kaisi hai"
- "AQI in Lucknow"

## What you need

The city or area. If missing, ask. A neighbourhood gives a closer station than a city name.

## Steps

1. Open the CPCB dashboard https://airquality.cpcb.gov.in/AQI_India/ with web_fetch and look for the nearest station and its AQI, main pollutant and time.
2. The CPCB real-time feed is also published at https://data.gov.in/resource/sameer-national-air-quality-index but needs a free API key and returned 403 to a plain fetch. Use it only if the user has a key.
3. If CPCB is not reachable, try OpenAQ v3 (https://docs.openaq.org/; it needs a free key, not confirmed here).
4. As a last fallback use the Open-Meteo air quality API https://open-meteo.com/en/docs/air-quality-api. Say clearly that this is a model value, not a CPCB station reading, and the scale differs.
5. Report the station name, the reading time and the category (Good to Severe). If the reading is more than a few hours old, say so.
6. If every source fails, say the data is not reachable and link the CPCB page. Never guess a number.
7. For advice use `in-aqi-health-advice`; for the next days use `in-aqi-forecast`.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's exact location.

## Reply

Answer in the user's language, short, key fact first.
First line: AQI number, category, station and time. Then one line on what it means and the next action.

## Sources

https://airquality.cpcb.gov.in/AQI_India/
https://data.gov.in/resource/sameer-national-air-quality-index
https://docs.openaq.org/
https://open-meteo.com/en/docs/air-quality-api
