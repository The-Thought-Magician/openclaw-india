---
name: in-cold-wave-fog
description: Warn about dense fog or cold wave and what it means for travel and health, from IMD and open forecasts (kohra, fog alert, cold wave, sheet lahar)
homepage: https://mausam.imd.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🌫️" },
    "india":
      {
        "area": "local-environment",
        "access": "public_page",
        "languages": ["hi", "en", "pa"],
        "users": ["drivers", "elders", "travellers"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=1641501",
        "checked": "2026-12-19",
      },
  }
---

# Cold wave and fog warning

## When to use

- "kal kohra kitna ghana rahega?"
- "Fog alert for highway Delhi to Agra"
- "ਕੱਲ੍ਹ ਧੁੰਦ ਕਿੰਨੀ ਹੋਵੇਗੀ?"

## What you need

The place or the route, and the day. For a route, ask for the main towns on the way.

## Steps

1. Get coordinates for each place.
2. Fetch the Open-Meteo forecast (https://open-meteo.com/en/docs) for temperature and visibility. Use the variable names on that page. Find the hours with the lowest visibility and the lowest temperature.
3. Read the IMD warning pages at https://mausam.imd.gov.in/ with web_fetch (no API). Look for the district or subdivision colour-coded warning for fog or cold wave. If the page cannot be read, say so.
4. If IMD and the forecast disagree, give the IMD warning first and the forecast as a second view.
5. Say what it means: for drivers, fog lights, slow speed, avoid early morning; for elders, stay warm and avoid early walks. Keep it general; for illness tell them to see a doctor.
6. For travel by train or flight, say delays are likely and to check the operator's own page.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the route after answering.

## Reply

Answer in the user's language, short, key fact first.
First line: warning level and the worst hours. Then the travel or health action.

## Sources

https://open-meteo.com/en/docs
https://mausam.imd.gov.in/
