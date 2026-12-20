---
name: in-weather-cyclone-tn
description: Give Tamil Nadu and Chennai rain and cyclone warnings and relief info from IMD and open forecasts (Chennai rain, cyclone, mazhai, northeast monsoon)
homepage: https://mausam.imd.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🌧️"
    },
    "india": {
      "area": "state-tamil-nadu",
      "access": "public_page",
      "languages": [
        "ta",
        "en"
      ],
      "users": [
        "everyone"
      ],
      "evidence": "https://tnsmart.rimes.int",
      "checked": "2026-12-19"
    }
  }
---

# TN weather and cyclone alerts

## When to use

- "Rain alert Chennai"
- "மழை எச்சரிக்கை"
- "Chennai mein aaj baarish hogi kya?"
- "Cyclone warning Tamil Nadu"

## What you need

The place (city or district) and the day.
For a forecast route, the user can name a nearby town if the place is small.

## Steps

1. Check the official warnings first: open https://mausam.imd.gov.in and read the current warning for Tamil Nadu or the district: colour code, date and wording.
2. TN-SMART, https://tnsmart.rimes.int, is the state's alert site. It did not load when last checked; try it and, if it fails, say so.
3. For a rain forecast, Open-Meteo (https://open-meteo.com) is free and needs no key. Read its documentation page for the forecast request and fetch it for the place's coordinates. Report it as a model forecast, not an official warning.
4. If official and model data differ, report both and trust the IMD warning.
5. For relief, shelters or emergencies, tell the user to call the official emergency numbers shown on the IMD or Tamil Nadu government pages, or the local authority. Do not quote a number you did not read.
6. If a page is down or has changed, say so and give the link.

## Privacy

Do not keep the user's login details, OTPs, ID numbers or phone numbers.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short.
First line: the warning level or rain chance for the place and day. Then what to do, in one or two lines. Keep it calm and short.

## Sources

https://mausam.imd.gov.in
https://tnsmart.rimes.int
https://open-meteo.com
