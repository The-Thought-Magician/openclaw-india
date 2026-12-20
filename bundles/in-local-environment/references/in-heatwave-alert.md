---
name: in-heatwave-alert
description: Check IMD heatwave or warm night alerts and temperature for your city and give heat precautions (loo, heatwave warning, garmi alert, IMD)
homepage: https://mausam.imd.gov.in/
metadata:
  {
    "openclaw": { "emoji": "☀️" },
    "india":
      {
        "area": "local-environment",
        "access": "public_page",
        "languages": ["hi", "en", "te", "mr"],
        "users": ["children", "elders", "farmers", "outdoor workers"],
        "evidence": "https://ndma.gov.in/sites/default/files/PDF/Guidelines/heatwaveguidelines.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Heatwave alert and safety

## When to use

- "loo chal rahi hai, kya karun?"
- "Heatwave warning Nagpur"
- "Is it safe for my kids to play outside in Hyderabad today?"

## What you need

The city or district, and who is at risk (children, elders, outdoor workers, farm work).

## Steps

1. Ask for the city.
2. Fetch the temperature forecast with web_fetch from Open-Meteo https://open-meteo.com/en/docs for the city's latitude and longitude; read daily maximum temperature for the next three days.
3. Check IMD https://mausam.imd.gov.in/ for any heatwave or warm night warning. It has no API; if the page cannot be read, ask for a screenshot.
4. Compare with the thresholds in the NDMA heat guidelines https://ndma.gov.in/sites/default/files/PDF/Guidelines/heatwaveguidelines.pdf and say if a warning is active.
5. Give precautions: drink water often, avoid outdoor work from noon to mid-afternoon, wear light cotton, keep children and elders indoors, and watch for dizziness or confusion.
6. If someone shows heat stroke signs, point to the `in-heat-stroke-first-aid` skill and tell them to call 108.

## Privacy

Do not keep the user's exact location after the answer.

## Reply

Reply in the user's language (Hindi, Telugu, Marathi or English).
First line: expected maximum temperature and whether an IMD warning is active.
Then the precautions for who is at risk.

## Sources

https://open-meteo.com/en/docs
https://mausam.imd.gov.in/
https://ndma.gov.in/sites/default/files/PDF/Guidelines/heatwaveguidelines.pdf
