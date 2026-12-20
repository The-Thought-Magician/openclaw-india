---
name: in-trip-weather
description: Give weather and hazards for a trip by dates, such as hills, beaches and deserts, from Open-Meteo and IMD (trip weather, Manali, snow, best time).
homepage: https://open-meteo.com/en/docs
metadata:
  {
    "openclaw": {
      "emoji": "🧳"
    },
    "india": {
      "area": "local-environment",
      "access": "public_page",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "families",
        "tourists"
      ],
      "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=1641501",
      "checked": "2026-12-19"
    }
  }
---

# Travel weather and best time

## When to use

- "Manali jaana hai 25 ko, snow hoga?"
- "What is the weather in Goa next weekend?"
- "Leh jane ka sahi time kya hai?"

## What you need

The destination, the travel dates and the type of trip (hills, beach, desert).

## Steps

1. Find the latitude and longitude of the destination.
2. Read the forecast docs at https://open-meteo.com/en/docs with `web_fetch` and request daily max and min temperature, precipitation and snowfall for the trip dates, with the timezone Asia/Kolkata. Use the parameters as the docs show.
3. Forecasts are reliable only for a few days ahead. For dates further away, say so and give only the general season pattern, marked as general.
4. Give hazards by type: landslides and snow on hill roads, rough sea on beaches, heat in deserts. Say to check IMD warnings at https://mausam.imd.gov.in/ before leaving.
5. If the API fails, say so and give the IMD link.

## Privacy

Do not keep names, phone numbers, addresses or exact location after the task.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language. First line: expected weather in one sentence for the dates. Then hazards and one packing tip.

## Sources

https://open-meteo.com/en/docs
https://mausam.imd.gov.in/
