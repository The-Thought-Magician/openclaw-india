---
name: in-drought-status
description: Say whether a district is in rainfall deficit or drought and what aid exists, from IMD data the user shares (sookha, rainfall deficit, drought relief)
homepage: https://mausam.imd.gov.in/
metadata:
  {
    "openclaw": { "emoji": "☀️" },
    "india":
      {
        "area": "local-environment",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["farmers"],
        "evidence": "https://mausam.imd.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Drought and rainfall deficit

## When to use

- "is saal sookha padega kya?"
- "Is my district in rainfall deficit this monsoon?"
- "बारिश कम है, सूखा राहत कैसे मिलेगी"

## What you need

The district and state. If the user has an IMD rainfall table, a screenshot or a state notice, ask them to send it.

## Steps

1. IMD district rainfall is at https://mausam.imd.gov.in/ (no API). Read it from a page or document the user sends; if you open the site yourself, say what you could and could not find.
2. Pull out the district's actual and normal rainfall and the percentage departure. IMD uses bands like deficient or large deficient; quote the label as written.
3. Say that a drought declaration is made by the state government; rainfall deficit alone is not a declaration. Check the state agriculture or revenue department notice.
4. For aid, name what the user can ask about: crop insurance (`in-crop-loss-intimation`), state relief and the district agriculture office. Do not state amounts.
5. If no data is found, say so; do not guess.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep farm or bank details.

## Reply

Answer in the user's language, short, key fact first.
First line: the district rainfall departure and its label, with the date. Then what the user can do.

## Sources

https://mausam.imd.gov.in/
