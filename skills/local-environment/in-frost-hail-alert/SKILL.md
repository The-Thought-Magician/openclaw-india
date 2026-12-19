---
name: in-frost-hail-alert
description: Warn farmers of frost, hail or cold wave from IMD and give crop protection steps (paala, olavrishti, cold wave, frost warning, kisan)
homepage: https://mausam.imd.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🌨️" },
    "india":
      {
        "area": "local-environment",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["farmers"],
        "evidence": "https://mausam.imd.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Frost and hail alert for crops

## When to use

- "paala padega kya?"
- "Will hail hit my wheat field this week?"
- "Cold wave ka alert hai, fasal kaise bachayein?"

## What you need

The district, the crop and its stage, and a screenshot or text of the IMD warning if the user has one.

## Steps

1. Ask for the district and crop.
2. Open IMD at https://mausam.imd.gov.in/ and find the district warning and the weather forecast. IMD has no API, so if the page cannot be read, ask the user to send a screenshot or the Mausam app alert and read that.
3. Read the warning type (cold wave, ground frost, hail, thunderstorm), the colour code and the dates.
4. For frost, suggest light irrigation in the evening, smoke or covering for small plots and nursery beds; for hail, suggest harvesting ripe crop early if possible and covering nurseries.
5. Say to confirm crop-specific advice with the local Krishi Vigyan Kendra or agriculture office; do not give dosage of any chemical.
6. If the crop is insured, remind the user to report loss to the insurer within the notice period on their policy.

## Privacy

Do not keep the user's field location or phone number after the answer.

## Reply

Reply in the user's language.
First line: warning type, dates and colour code for the district.
Then two or three protection steps for the crop.

## Sources

https://mausam.imd.gov.in/
