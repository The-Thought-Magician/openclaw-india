---
name: in-weather-week
description: Give a plain-language 7-day weather forecast for an Indian town or district (mausam, IMD, barish, temperature, 7 day forecast).
homepage: https://open-meteo.com/en/docs
metadata:
  {
    "openclaw": { "emoji": "🌦️" },
    "india":
      {
        "area": "local-environment",
        "access": "public_page",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=1641501",
        "checked": "2026-12-19",
      },
  }
---

# 7-day forecast

## When to use

- "is hafte ka mausam batao"
- "Weather in Jaipur this week"
- "Kal barish hogi kya Pune me?"

## What you need

A town, city or district name.
If it is missing or could match several places, ask for the state too.

## Steps

1. Read the Open-Meteo documentation at https://open-meteo.com/en/docs to get the current forecast and geocoding endpoints and parameter names; they are free, need no key and are for non-commercial use.
2. Use `web_fetch` to look up the place's latitude and longitude with the geocoding service described in the docs, restricted to India. If several matches come back, confirm the state with the user.
3. Fetch the daily forecast for 7 days: maximum and minimum temperature, rain amount or chance, and wind, with timezone Asia/Kolkata.
4. For warnings (heat wave, heavy rain, cyclone) point the user to the IMD site https://mausam.imd.gov.in/ . It has no documented API, so do not scrape it; ask the user to open it, or read a page or screenshot they send.
5. If Open-Meteo is down or returns an error, say so, and send the user to https://mausam.imd.gov.in/ . Do not make up a forecast.
6. Convert the numbers to plain words, for example "hot and dry" or "rain likely on Thursday". Say the data is a model forecast and can change.

## Privacy

Do not keep the user's location after the answer unless they ask for a daily forecast.

## Reply

Reply in the user's language (Hindi or English), short.
First line: the overall pattern for the week in one sentence.
Then one line per day with temperature range and rain.
End with the IMD link for official warnings.

## Sources

https://open-meteo.com/en/docs
https://mausam.imd.gov.in/
https://pib.gov.in/PressReleasePage.aspx?PRID=1641501
