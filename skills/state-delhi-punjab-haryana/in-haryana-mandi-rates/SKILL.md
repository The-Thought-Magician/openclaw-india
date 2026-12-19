---
name: in-haryana-mandi-rates
description: Show Haryana mandi prices and MSP from Agmarknet and explain how to read them; no free API is used (mandi bhav, gehun ka bhav, MSP, Agmarknet)
homepage: https://agmarknet.gov.in
metadata:
  {
    "openclaw": { "emoji": "🌾" },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "guide",
        "languages": ["hi", "en"],
        "users": ["farmers"],
        "evidence": "https://data.gov.in/resource/current-daily-price-various-commodities-various-markets-mandi",
        "checked": "2026-12-19",
      },
  }
---

# Haryana mandi prices

## When to use

- "gehun ka bhav Karnal"
- "What is the mandi price of mustard in Hisar today?"
- "Aaj sarson ka rate kya hai?"

## What you need

The crop, the mandi or district, and the date. Prices change daily.

## Steps

1. Tell the user to open the public Agmarknet pages at https://agmarknet.gov.in and search the crop, state Haryana and the mandi. You do not act on the site.
2. The data.gov.in daily price resource lists the API as unavailable and needing a request, so do not use it as a free API: https://data.gov.in/resource/current-daily-price-various-commodities-various-markets-mandi .
3. If the user sends a screenshot or table, read it and give min, max and modal prices per quintal as shown, with the date.
4. MSP is announced by the Government of India; read it from an official notice the user sends or point to the official page. Do not quote an MSP from memory.
5. If the site is down or the mandi has no data for that day, say so and suggest the nearest mandi office.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Nothing sensitive is needed; do not keep the user's location after the chat.

## Reply

Reply in the user's language, short.
First line: the key fact (status, amount, due date or answer), then the next action.
If something could not be confirmed, say so and link the official page.

## Sources

https://agmarknet.gov.in
https://data.gov.in/resource/current-daily-price-various-commodities-various-markets-mandi
