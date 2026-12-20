---
name: in-mp-mandi-rate
description: Show daily mandi crop prices for a district in MP or Chhattisgarh from Agmarknet and data.gov.in (mandi bhav, soybean bhav, mandi rate)
homepage: https://agmarknet.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🌽" },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "public_page",
        "languages": ["hi", "en"],
        "users": ["farmers"],
        "evidence": "https://data.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# MP and CG mandi bhav

## When to use

- "aaj ka soybean bhav Indore"
- "wheat mandi rate Raipur"
- "gehu ka bhav Bhopal mandi"

## What you need

The crop, the mandi or district and the state (MP or CG). For the API the user needs a free personal data.gov.in key; ask them to sign up on the site if they have none, and do not store the key.

## Steps

1. Open https://agmarknet.gov.in/ with web_fetch and look for the daily price page for the state, district, market and commodity.
2. If the page needs a form or captcha, use the data.gov.in Agmarknet daily-price resource (find it on https://data.gov.in/) with the user's own API key and filter by state, district and commodity. Do not create any key for the user.
3. https://mpmandiboard.gov.in/ is the state mandi board page; it may block automated access and has no API, so use it only as a link for the user.
4. Read the market, commodity, variety, minimum, maximum and modal price, and the arrival date. Say if the data is not from today.
5. If no row is found, say so; do not estimate a price.
6. Say that prices are per quintal only if the source says so.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language (Hindi or English).
Give the modal price and date first, then the min and max, and the market name.

## Sources

https://agmarknet.gov.in/
https://data.gov.in/
https://mpmandiboard.gov.in/
