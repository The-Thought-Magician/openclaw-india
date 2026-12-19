---
name: in-mandi-price-2
description: Look up daily mandi prices for UP crops and districts from Agmarknet open data (mandi bhav, aaloo, gehu, modal price, data.gov.in).
homepage: https://www.data.gov.in/resource/current-daily-price-various-commodities-various-markets-mandi
metadata:
  {
    "openclaw": { "emoji": "🥔" },
    "india":
      {
        "area": "state-up",
        "access": "public_page",
        "languages": ["hi"],
        "users": ["farmers", "rural"],
        "evidence": "https://data.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Mandi rates for UP mandis

## When to use

- "Lucknow mandi mein aaloo ka bhav"
- "Lucknow mandi mein aaloo ka bhav"
- "What is the wheat price in Kanpur mandi today?"

## What you need

The crop (commodity), the mandi or district in Uttar Pradesh, and the date if not today.
A data.gov.in API key; if the user has none, tell them to sign up on data.gov.in.

## Steps

1. Ask for the crop and the mandi or district if missing.
2. Use web_fetch on the data.gov.in resource https://www.data.gov.in/resource/current-daily-price-various-commodities-various-markets-mandi with the user's API key, filtered by state Uttar Pradesh, the district or market and the commodity. Read the API page for the exact filter names; do not guess them.
3. Read the arrival date, minimum, maximum and modal price and the unit shown on the page.
4. If there is no row for that day or mandi, say so and show the nearest date or nearby mandi you found. Do not estimate.
5. If the API fails or the key is rejected, tell the user to check the linked page or sign up for a key.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Do not keep the API key after the chat.

## Reply

Answer in the user's language, short, with the key fact first: modal price per quintal with date and mandi first, then the range.

## Sources

https://www.data.gov.in/resource/current-daily-price-various-commodities-various-markets-mandi
https://data.gov.in/
