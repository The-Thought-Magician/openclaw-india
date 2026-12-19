---
name: in-christian-liturgical-calendar
description: Send the daily Mass readings and feast day from the USCCB site (today's reading, liturgical calendar, daily Mass, Bible reading).
homepage: https://bible.usccb.org/readings.rss
metadata:
  {
    "openclaw": { "emoji": "✝️" },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "public_page",
        "languages": ["en", "ml"],
        "users": ["christians"],
        "evidence": "https://bible.usccb.org",
        "checked": "2026-12-19",
      },
  }
---

# Daily Mass readings

## When to use

- "Today's reading"
- "Aaj ka Mass reading batao"
- "ഇന്നത്തെ വായന"

## What you need

The date, which defaults to today in IST, and the language if not English. No login is needed.

## Steps

1. Try the readings feed at https://bible.usccb.org/readings.rss with `web_fetch`. This address is unverified and the daily-bible-reading page returned 403 to bots, so if it fails, link https://bible.usccb.org and ask the user to open it.
2. Read the entry for the date: feast or day name, first reading, psalm, gospel, with references.
3. State clearly that these are US Catholic readings and may differ from the Indian calendar, for example on a feast kept on another date in India. For Malayalam or other languages, say the text is in English and offer to share the references only.
4. Do not translate scripture from memory; quote only the text the page gives.

## Privacy

Nothing personal is needed; do not store anything.

## Reply

Answer in the user's language.
First line: the day or feast and the Gospel reference. Then the readings, short. Note that the source is the USCCB, not an Indian conference.

## Sources

https://bible.usccb.org
