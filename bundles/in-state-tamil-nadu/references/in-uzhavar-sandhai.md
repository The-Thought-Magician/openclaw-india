---
name: in-uzhavar-sandhai
description: Check daily vegetable and market prices for Tamil Nadu from Agmarknet (Uzhavar sandhai, thakkali vilai, market rate, mandi price)
homepage: https://www.tnagrisnet.tn.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🥬"
    },
    "india": {
      "area": "state-tamil-nadu",
      "access": "public_page",
      "languages": [
        "ta",
        "en"
      ],
      "users": [
        "farmers",
        "shoppers"
      ],
      "evidence": "https://agmarknet.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Uzhavar sandhai prices

## When to use

- "Thakkali vilai innaiku"
- "Aaj Chennai mein tamatar ka mandi bhav kya hai?"
- "இன்றைய காய்கறி விலை"
- "Onion rate in Tamil Nadu today"

## What you need

The vegetable or crop, the district or market, and the date (default today).
The user's own data.gov.in API key is needed only for the dataset route.

## Steps

1. Open https://agmarknet.gov.in with web_fetch and find the daily price report for the state Tamil Nadu, the crop and the market. Read min, max and modal price and the arrival date.
2. The same prices may also be on the data.gov.in Agmarknet datasets, which need a free personal API key. This route is unverified; use it only if the user has a key.
3. For Tamil Nadu agriculture marketing information, https://www.tnagrisnet.tn.gov.in is the state portal.
4. Mandi prices are wholesale and can differ from Uzhavar sandhai retail prices. Say this.
5. If the page does not load, has no data for that day or the layout changed, say so, give the date of the latest data you found, and give the link.

## Privacy

Do not keep the user's login details, OTPs, ID numbers or phone numbers.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short.
First line: the crop, market, date and the modal price per quintal or as listed. Then min and max.

## Sources

https://agmarknet.gov.in
https://www.tnagrisnet.tn.gov.in
