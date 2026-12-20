---
name: in-mandi-price-compare
description: Show today's mandi rates for vegetables and grains to plan buying (mandi bhav, Agmarknet, wholesale price, APMC, pyaaz, tamatar).
homepage: https://agmarknet.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🥬" },
    "india":
      {
        "area": "small-business",
        "access": "public_page",
        "languages": ["hi", "en", "mr"],
        "users": ["grocers", "vegetable vendors"],
        "evidence": "https://agmarknet.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Wholesale mandi price check

## When to use

- "Aaj pyaaz ka mandi bhav kya hai"
- "Tamatar ka bhav Pune mandi mein?"
- "Compare wheat prices in two nearby mandis."

## What you need

The commodity, the state and the mandi or district. Ask for any that is missing.
Optionally the user's usual buying rate to compare.

## Steps

1. Prices come from Agmarknet data. Open https://agmarknet.gov.in/ with web_fetch, or use the open data on https://data.gov.in/ (an individual can get a free API key there; ask the user for it, never invent one). The resource id for the daily price dataset is not confirmed here, so search the dataset on data.gov.in to find it.
2. Read: commodity, variety, market, date, minimum, maximum and modal price. Prices are usually per quintal; convert to per kg only by dividing by 100 and say so.
3. If asked to compare, line up the same commodity and date across mandis, and state the dates used. Do not mix dates.
4. If today's date has no entry, use the latest date shown and say which. Many mandis report late or not at all.
5. If the site is down or the page layout changed, say so and give the link. Do not quote a price from memory.
6. Wholesale rates are not shop prices: remind the user to add transport, loading and wastage before pricing.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Give the modal price with unit and date first, then the min and max, then the comparison if asked.

## Sources

https://agmarknet.gov.in/
https://data.gov.in/
