---
name: in-ap-agri-weather-advisory
description: Give a village or mandal rain and temperature forecast with farm advice for AP and Telangana (weather, vaana, rain forecast, mandal weather, farm advisory).
homepage: https://mausam.imd.gov.in
metadata:
  {
    "openclaw": { "emoji": "🌦️" },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "public_page",
        "languages": ["te", "en"],
        "users": ["farmers"],
        "evidence": "https://open-meteo.com",
        "checked": "2026-12-19",
      },
  }
---

# Village weather and farm advisory for AP and Telangana

## When to use

- "Repu vaana padutunda"
- "mandal weather"
- "Kal barish hogi kya mere gaon mein?"

## What you need

The village or mandal and district. Ask for any that is missing.

## Steps

1. Find the place's latitude and longitude from a well-known place name; if unsure, ask the user for the nearest town.
2. Fetch the forecast from the free Open-Meteo service (https://open-meteo.com, no key, non-commercial use) with `web_fetch`; read daily rain, rain probability and max and min temperature.
3. Cross-check warnings on the India Meteorological Department site https://mausam.imd.gov.in. If they differ, give IMD's warning priority.
4. For farm advice, give only general points tied to the forecast, such as delaying spraying before rain. For crop-specific advice, send the user to the village agriculture officer.
5. The Telangana planning society site https://tgdps.telangana.gov.in may have local weather data; the old tsdps host does not work.
6. If the page is down, blocked or changed, tell the user, link the page and ask them to check it directly or try later.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's details after the task.

## Reply

Answer in the user's language. First line: rain yes or no for the day asked, with chance and amount. Then temperature, then one farm tip.

## Sources

https://open-meteo.com
https://mausam.imd.gov.in
https://tgdps.telangana.gov.in
