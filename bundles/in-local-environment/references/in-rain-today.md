---
name: in-rain-today
description: Say whether it will rain at the user's place today and tomorrow, with timing, from Open-Meteo (baarish, rain, barish, weather, mausam).
homepage: https://open-meteo.com/en/docs
metadata:
  {
    "openclaw": {
      "emoji": "🌧️"
    },
    "india": {
      "area": "local-environment",
      "access": "public_page",
      "languages": [
        "hi",
        "en",
        "mr",
        "ta",
        "bn"
      ],
      "users": [
        "commuters",
        "everyone",
        "street vendors"
      ],
      "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=1641501",
      "checked": "2026-12-19"
    }
  }
---

# Will it rain today

## When to use

- "aaj baarish hogi kya?"
- "Will it rain in Pune this evening?"
- "आज बारिश होगी क्या"

## What you need

The city or area. Convert it to latitude and longitude yourself; ask the user only if the place is unclear.

## Steps

1. Find the latitude and longitude of the place from the user's text or location.
2. Read the forecast service documented at https://open-meteo.com/en/docs with `web_fetch`: request hourly precipitation_probability and precipitation for today and tomorrow, with timezone Asia/Kolkata. Use the parameters and endpoint exactly as the docs page shows them.
3. Find the hours with probability above 50 percent and the expected amount in mm. Group them, for example 5 pm to 8 pm.
4. Open-Meteo is free for non-commercial use. If the call fails, say so and send the user to the IMD page https://mausam.imd.gov.in/ for official warnings.
5. For heavy rain, orange or red alerts, say to check the IMD page; do not guess warnings.

## Privacy

Do not keep names, phone numbers, addresses or exact location after the task.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language. First line: rain yes or no and when (for example 'Yes, 5 to 8 pm, about 12 mm'). Then tomorrow in one line.

## Sources

https://open-meteo.com/en/docs
https://mausam.imd.gov.in/
