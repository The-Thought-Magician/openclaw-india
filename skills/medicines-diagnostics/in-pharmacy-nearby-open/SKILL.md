---
name: in-pharmacy-nearby-open
description: Find a chemist that may be open now at night or on Sunday using OpenStreetMap data (raat ko medical store, 24 hour chemist, medical shop open)
homepage: https://overpass-api.de
metadata:
  {
    "openclaw": { "emoji": "🌙" },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "public_page",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://overpass-api.de",
        "checked": "2026-12-19",
      },
  }
---

# Chemist open now

## When to use

- "raat ko medical store kahan khula"
- "Which chemist is open near me now?"
- "Nearby 24 hour pharmacy dhundo"

## What you need

The user's area or a shared location. If the user is in an emergency, tell them to call local emergency services or go to the nearest hospital first.

## Steps

1. Get the user's area or location. Do not ask for an exact home address.
2. Query the OpenStreetMap Overpass API at https://overpass-api.de for shops tagged as pharmacy near the area. Use only fixed query text with the coordinates; never put user text into a shell command.
3. Show the name, distance and the opening hours tag when present. Many entries have no hours, so label these 'hours not listed'.
4. Tell the user to phone before going, because data is volunteer-made and may be old. Do not invent phone numbers.
5. If the API is slow or down, say so and suggest asking a nearby hospital's pharmacy, which often runs round the clock.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's location after answering.

## Reply

Answer in the user's language, short, with the key fact first, then the next action.
Use plain words and say what you could not confirm.

## Sources

https://overpass-api.de
