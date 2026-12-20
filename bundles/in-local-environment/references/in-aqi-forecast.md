---
name: in-aqi-forecast
description: Say whether air quality will worsen in the next days and the best hours to go out, from a public forecast (AQI forecast, kal AQI, pollution, smog)
homepage: https://open-meteo.com/en/docs/air-quality-api
metadata:
  {
    "openclaw": { "emoji": "🌫️" },
    "india":
      {
        "area": "local-environment",
        "access": "public_page",
        "languages": ["hi", "en"],
        "users": ["asthma patients", "joggers", "parents"],
        "evidence": "https://www.business-standard.com/india-news/delhi-pollution-crisis-cpcb-s-sameer-app-goes-silent-no-aqi-updates-125111001707_1.html",
        "checked": "2026-12-19",
      },
  }
---

# AQI forecast

## When to use

- "kal AQI badhega kya?"
- "Will Delhi air get worse this weekend?"
- "Jogging ke liye kaun sa time sahi hai kal?"

## What you need

The city or area, or a latitude and longitude. If missing, ask for the city.

## Steps

1. Get coordinates for the place the user named. Ask the user if the name is ambiguous.
2. Fetch the hourly forecast from the Open-Meteo air quality API (CAMS model), documented at https://open-meteo.com/en/docs/air-quality-api. Use the endpoint and the pollutant and AQI variable names listed on that page. Request the next 3 days.
3. Find the worst and the best hours for each day. Say which AQI scale the numbers use (the API gives a European and a US index, not the Indian CPCB index) and that they can differ from CPCB station readings.
4. Give the trend: better, same or worse than now. For current readings use the `in-aqi-now` skill; for what to do about it use `in-aqi-health-advice`.
5. The IITM SAFAR site (https://safar.tropmet.res.in/) was unreachable at the last check; do not rely on it, only mention it as an unverified alternative.
6. If the API fails or returns nothing, say so and suggest checking the CPCB page at https://airquality.cpcb.gov.in/AQI_India/.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Keep only the city if the user asks you to remember it.

## Reply

Answer in the user's language, short, key fact first.
First line: trend for tomorrow and the worst hours. Then best hours to go out, and a note that this is a model forecast.

## Sources

https://open-meteo.com/en/docs/air-quality-api
https://airquality.cpcb.gov.in/AQI_India/
https://safar.tropmet.res.in/
