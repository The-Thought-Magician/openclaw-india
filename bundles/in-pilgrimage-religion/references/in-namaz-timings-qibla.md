---
name: in-namaz-timings-qibla
description: Give daily namaz times, Ramadan sehri and iftar times and Qibla direction for a city (namaz ka waqt, Sehri, Iftar, Qibla, prayer times)
homepage: https://aladhan.com/prayer-times-api
metadata:
  {
    "openclaw": { "emoji": "🕌" },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "public_page",
        "languages": ["ur", "hi", "en"],
        "users": ["muslims all ages", "travellers"],
        "evidence": "https://aladhan.com/prayer-times-api",
        "checked": "2026-12-19",
      },
  }
---

# Namaz, Sehri and Iftar timings and Qibla

## When to use

- "Aaj ki namaz ka waqt"
- "Qibla kis taraf hai"
- "Sehri aur iftar ka time Lucknow"
- "Prayer times for Hyderabad today"

## What you need

The city (or latitude and longitude) and the date. The calculation method is a user choice; if the user does not say, use the page's default and say which you used.

## Steps

1. Read the API guide at https://aladhan.com/prayer-times-api with web_fetch and follow its endpoint format for prayer times by city and for the Qibla direction. The page is live; its terms and key rules were not stated, so read them and respect them.
2. Send only the city, country and date. Never put other user text in the request.
3. Read Fajr, Dhuhr, Asr, Maghrib and Isha from the response. In Ramadan, sehri ends at Fajr (Imsak) and iftar is at Maghrib. Convert to Indian time and show 12-hour format.
4. For Qibla, report the bearing in degrees from North as the API returns, and say to confirm with a compass app.
5. Different mosques and schools (Hanafi, Shafi'i) use different methods. Tell the user local masjid timings may differ by a few minutes.
6. If the API fails, say so and ask the user to check their local masjid or the linked page.

## Privacy

Do not store the user's city or location after the task unless the user asks you to keep it.

## Reply

Answer in the user's language, short, with the key fact first, then the next action. Give the times in a short list with the city and date, and say which method was used.

## Sources

https://aladhan.com/prayer-times-api
