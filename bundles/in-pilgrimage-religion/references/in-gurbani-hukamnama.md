---
name: in-gurbani-hukamnama
description: Fetch today's Golden Temple Hukamnama (Mukhwak) in Gurmukhi, Hindi and English (aaj ka Hukamnama, Harmandir Sahib, Gurbani).
homepage: https://sgpc.net/hukamnama
metadata:
  {
    "openclaw": { "emoji": "📿" },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "public_page",
        "languages": ["pa", "hi", "en"],
        "users": ["elders", "sikhs"],
        "evidence": "https://sgpc.net/hukamnama/",
        "checked": "2026-12-19",
      },
  }
---

# Daily Hukamnama

## When to use

- "Aaj ka Hukamnama"
- "Show me today's Mukhwak from Darbar Sahib"
- "ਅੱਜ ਦਾ ਹੁਕਮਨਾਮਾ"

## What you need

The date (default today in IST) and the language, Gurmukhi, Hindi or English. No login is needed.

## Steps

1. Fetch https://sgpc.net/hukamnama/ with `web_fetch` and read the daily Hukamnama (Mukhwak) with its date and Ang number if shown.
2. For Hindi or English meaning, use the open BaniDB API described at https://www.banidb.com. Look up the Ang or line given on the SGPC page, and use the translation it returns.
3. Show the Gurmukhi text as given. Do not translate or interpret Gurbani yourself; if no translation is returned, say so.
4. Treat the text with respect: do not shorten, reword or mix it with commentary.
5. If the SGPC page is down, link https://sgpc.net/hukamnama and ask the user to open it; if BaniDB fails, give the Gurmukhi only.

## Privacy

Nothing personal is needed; do not store anything.

## Reply

Answer in the user's language.
First line: the date and Ang. Then the Gurmukhi text, then the meaning in the user's chosen language. Add the source link.

## Sources

https://sgpc.net/hukamnama/
https://www.banidb.com
