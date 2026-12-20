---
name: in-landslide-warning
description: Warn about landslide risk in hill districts using rainfall, GSI bulletins and Sachet alerts (landslide alert, bhuskhalan, pahad, GSI, road closed)
homepage: https://www.gsi.gov.in/
metadata:
  {
    "openclaw": { "emoji": "⛰️" },
    "india":
      {
        "area": "local-environment",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["drivers", "hill residents", "pilgrims"],
        "evidence": "https://apps.apple.com/app/sachet/id6443882278",
        "checked": "2026-12-19",
      },
  }
---

# Landslide warning

## When to use

- "Uttarakhand me landslide ka alert?"
- "Is it safe to drive to Kedarnath tomorrow after this rain?"
- "Pahad par barish hai, raasta band to nahi?"

## What you need

The district or route and the travel date.
If the user has a Sachet alert, a GSI bulletin or a road notice, ask them to send it.

## Steps

1. Ask for the district or route.
2. Check the GSI site https://www.gsi.gov.in/ for any landslide bulletin. GSI posts PDFs and pages with no API, so if nothing is found, ask the user to send a screenshot.
3. Ask the user to install and read the Sachet app alerts for the district; read any alert they forward.
4. Check heavy rain forecasts from IMD https://mausam.imd.gov.in/ for the same district.
5. Say clearly: heavy rain with a bulletin or alert means avoid travel on hill roads and follow the local administration and road department notices.
6. Do not declare a road safe. Say conditions can change within hours and to check the latest notices.

## Privacy

Do not keep the user's route or vehicle number after the answer.

## Reply

Reply in the user's language.
First line: whether an alert is active for the district, or "none found".
Then the advice and the source.

## Sources

https://www.gsi.gov.in/
https://mausam.imd.gov.in/
https://sachet.ndma.gov.in/
