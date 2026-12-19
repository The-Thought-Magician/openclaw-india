---
name: in-weather-advisory-voice
description: Tell the weather forecast for a district in simple words, for reading aloud (kal baarish hogi, mausam, rain forecast, barish, farmer weather).
homepage: https://open-meteo.com/en/docs
metadata:
  {
    "openclaw": { "emoji": "🌦️" },
    "india":
      {
        "area": "language-access",
        "access": "public_page",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["farmers"],
        "evidence": "https://news.microsoft.com/source/asia/features/with-help-from-next-generation-ai-indian-villagers-gain-easier-access-to-government-services/",
        "checked": "2026-12-19",
      },
  }
---

# Weather forecast by voice

## When to use

- "kal baarish hogi?"
- "Is hafte mausam kaisa rahega, spray karna hai"
- "What is the rain forecast for my village tomorrow?"

## What you need

The village, town or district and the state.
If the place name could mean two places, ask for the district.
The user may send a voice note; read its text and answer in the same language.

## Steps

1. Find the latitude and longitude of the place.
   Use the geocoding service described on https://open-meteo.com/en/docs; if you cannot, ask the user for a nearby big town.
2. Fetch the forecast with the Open-Meteo forecast API described on that page.
   Ask for daily rain chance, daily rain amount, maximum and minimum temperature, and wind, with the timezone set to Asia/Kolkata.
3. Turn the numbers into plain words for the day asked: rain likely or not, how much, hot or cool, windy or calm.
4. If the user asks about spraying, sowing or harvest, give only the weather facts for those days.
   For crop advice, point to the local agriculture office or the official IMD page https://mausam.imd.gov.in, which has no documented open API, so do not scrape it.
5. If the API is down or the page has changed, say so and link https://mausam.imd.gov.in for the official forecast.
6. Open-Meteo is free for non-commercial use only; do not use it for a paid service.

## Privacy

Do not keep the user's exact location after the answer.
Keep only the district if the user asks for daily updates.

## Reply

Reply in the user's language, in two or three short sentences that are easy to read aloud.
First the answer for the day asked, for example "Kal baarish ki sambhavna hai, lagbhag 5 mm".
Then one line on the next day or two.
Say the forecast can change.

## Sources

https://open-meteo.com/en/docs
https://mausam.imd.gov.in
