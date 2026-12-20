---
name: in-farm-weather-advice
description: Give the IMD district agromet advisory for the week (sowing, spraying, irrigation) from the Meghdoot app or a bulletin (kheti mausam, agromet, spray, Meghdoot)
homepage: https://mausam.imd.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🚜" },
    "india":
      {
        "area": "local-environment",
        "access": "document",
        "languages": ["en", "gu", "hi", "mr", "pa", "te"],
        "users": ["farmers"],
        "evidence": "https://meghdoot.imd.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Farm weather advisory

## When to use

- "kheti ke liye mausam salah"
- "aaj spray karna chahiye?"
- "Should I irrigate my crop this week?"

## What you need

The district, the crop and its stage. If the user has the advisory (a bulletin, a photo or an SMS), ask them to send it.

## Steps

1. Tell the user the official source is the IMD-ICAR Meghdoot app (https://meghdoot.imd.gov.in/) and the IMD agromet advisories, found via https://mausam.imd.gov.in/. There is no API, and the old agromet.php page returned 404.
2. If the user sends the advisory, read the district section: rainfall, temperature, wind, and the advice for sowing, spraying, irrigation and harvest.
3. Turn it into a plain answer for their crop. For "should I spray today", look for rain or high wind in the advisory; if rain is forecast, say the advisory suggests holding off.
4. Do not recommend a pesticide, dose or brand; for that tell the user to ask the Krishi Vigyan Kendra or the agriculture office.
5. If there is no advisory, say so and tell the user to open the Meghdoot app.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep farm location details.

## Reply

Answer in the user's language, short, key fact first.
First line: the advice for the crop this week. Then the next action and the advisory date.

## Sources

https://meghdoot.imd.gov.in/
https://mausam.imd.gov.in/
