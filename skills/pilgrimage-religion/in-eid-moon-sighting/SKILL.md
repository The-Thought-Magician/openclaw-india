---
name: in-eid-moon-sighting
description: Give the Hijri date and expected Eid or Ramadan date from the Aladhan calendar; Indian committees decide sighting (Eid kab hai, chand, Ramzan).
homepage: https://aladhan.com/islamic-calendar-api
metadata:
  {
    "openclaw": { "emoji": "🌙" },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "public_page",
        "languages": ["ur", "hi"],
        "users": ["muslims"],
        "evidence": "https://aladhan.com",
        "checked": "2026-12-19",
      },
  }
---

# Eid and Islamic calendar dates

## When to use

- "Eid kab hai"
- "Aaj Hijri date kya hai?"
- "Ramzan kab shuru hoga?"

## What you need

The event or date asked. No login is needed.

## Steps

1. Use the Aladhan Islamic calendar API described at https://aladhan.com/islamic-calendar-api, fetched with `web_fetch`, to get the computed Hijri date for a Gregorian date or the Gregorian date for an Islamic month.
2. For Eid or Ramadan, give the computed date and say it is a calculation. In India the date is decided by local moon-sighting committees and can differ by a day.
3. For the actual announcement, ask the user to follow their local committee or Imam; do not name a committee as the authority unless the user does.
4. If the API fails, link https://aladhan.com and ask the user to check it.

## Privacy

Nothing personal is needed; do not store anything.

## Reply

Answer in the user's language.
First line: the computed date, marked as expected. Then the note that the local sighting may move it by one day, and the next action.

## Sources

https://aladhan.com
https://aladhan.com/islamic-calendar-api
