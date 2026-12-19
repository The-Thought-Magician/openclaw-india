---
name: in-voice-news-briefing
description: Give a short spoken news and weather briefing in the user's language (khabar, news, mausam, IMD, daily briefing)
homepage: https://mausam.imd.gov.in
metadata: {"openclaw": {"emoji": "📰"}, "india": {"area": "language-access", "access": "document", "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"], "users": ["elders", "low-literacy", "rural", "women"], "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai", "checked": "2026-12-19"}}
---

# Spoken news and weather briefing

## When to use

- "aaj ki khabar sunao"

## What you need

The user's language, city or district, and the topics they want (local, national, farming, sports).

## Steps

1. Fetch headlines from public news RSS feeds from reputable Indian news outlets that the user has chosen or agreed to; do not scrape pages that forbid it.
2. Fetch the weather from the India Meteorological Department at https://mausam.imd.gov.in for the user's city or district. If the page does not load or changed, say so and give no forecast.
3. Pick five or fewer items. For each, give one plain sentence in the user's language with the outlet's name.
4. Mention a weather warning first if the IMD page shows one for the user's area.
5. Do not add opinions. If a story is unconfirmed, say so.
6. Offer a voice note if the voice service is set up.

## Privacy

Keep only the user's city and language if they want a daily briefing.

## Reply

Reply in the language the user wrote or spoke in, in the same script; if unsure, ask once which language they want.
Weather first if there is a warning, else news first. Short, spoken style, in the user's language.

## Sources

https://mausam.imd.gov.in
