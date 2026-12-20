---
name: in-cyclone-track
description: Explain a cyclone's path, expected landfall, wind and rain in simple words from IMD bulletins (cyclone track, landfall, tufan, IMD RSMC)
homepage: https://rsmcnewdelhi.imd.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🌪️" },
    "india":
      {
        "area": "local-environment",
        "access": "document",
        "languages": ["hi", "en", "or", "ta", "te", "bn", "gu"],
        "users": ["coastal residents", "fishers"],
        "evidence": "https://apps.apple.com/app/sachet/id6443882278",
        "checked": "2026-12-19",
      },
  }
---

# Cyclone track and landfall

## When to use

- "cyclone kab takrayega?"
- "तूफान कहाँ पहुँचा"
- "Where will the cyclone make landfall and when?"

## What you need

The user's district or coast. If they have a bulletin, a screenshot or an alert text, ask them to send it.

## Steps

1. Open the IMD RSMC New Delhi bulletins at https://rsmcnewdelhi.imd.gov.in/ with web_fetch (public pages, no API). If the user sent a bulletin, read that instead.
2. Pull out: system name, current position and time, intensity, the forecast track, expected landfall place and time, wind speed, rain and sea warnings.
3. Explain in simple words: where it is, where it is going, when it reaches the user's area, and what the winds and rain will be.
4. If the bulletin is old, say its time. GDACS or JTWC can be used as a fallback if the IMD page is unreachable, but name them as non-Indian sources.
5. For fishers, give the sea warning as written in the bulletin; do not give your own advice to go out to sea.
6. Point to `in-cyclone-prep-checklist` for preparation and `in-disaster-alert-local` for official alerts.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's location.

## Reply

Answer in the user's language, short, key fact first.
First line: where it is, landfall place and time. Then wind and rain, and one action.

## Sources

https://rsmcnewdelhi.imd.gov.in/
