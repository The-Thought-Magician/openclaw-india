---
name: in-uv-index
description: Give today's UV index and sun-safety advice for outdoor workers and parents from Open-Meteo (UV, dhoop, sunscreen, heat, sun safety).
homepage: https://open-meteo.com/en/docs
metadata:
  {
    "openclaw": {
      "emoji": "☀️"
    },
    "india": {
      "area": "local-environment",
      "access": "public_page",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "outdoor workers",
        "parents"
      ],
      "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=1641501",
      "checked": "2026-12-19"
    }
  }
---

# UV and sun safety

## When to use

- "aaj dhoop kitni tez hai?"
- "What is the UV index in Jaipur at noon?"
- "Bachche ko dhoop me bhejna theek hai?"

## What you need

The city or area, and the time of day the user will be outside.

## Steps

1. Find the latitude and longitude of the place.
2. Read https://open-meteo.com/en/docs with `web_fetch` and request hourly uv_index for today with timezone Asia/Kolkata, using the parameters as the docs show.
3. Find the peak value and the hours when it is at its highest.
4. Give plain advice: avoid the peak hours, wear a hat and light full sleeves, drink water, use sunscreen; for a child or someone with a skin condition, say to ask a doctor.
5. If the call fails, say so and give the link.

## Privacy

Do not keep names, phone numbers, addresses or exact location after the task.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language. First line: UV index peak and the time (for example 'UV 9 at 1 pm, very high'). Then 2 safety tips.

## Sources

https://open-meteo.com/en/docs
