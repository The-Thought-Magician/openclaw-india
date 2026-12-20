---
name: in-ap-agri-agri-market-price
description: Find daily mandi and market yard crop prices in AP and Telangana from Agmarknet (mandi rate, ratu, cotton, chilli, paddy, market yard price).
homepage: https://agmarknet.gov.in
metadata:
  {
    "openclaw": { "emoji": "🌾" },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "public_page",
        "languages": ["te", "en"],
        "users": ["farmers", "traders"],
        "evidence": "https://agmarknet.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Mandi price at AP and Telangana market yards

## When to use

- "Warangal cotton ratu eppudu"
- "chilli price Guntur"
- "What is the paddy price at Kurnool market yard today?"

## What you need

The crop, the market (mandi) name or district, and the state. Ask for any that is missing.

## Steps

1. Open https://agmarknet.gov.in with `web_fetch` and use its price search for the state (Andhra Pradesh or Telangana), the commodity and the market.
2. Read the date, minimum price, maximum price and modal price for each row. Prices are per quintal unless the page says otherwise.
3. If the market has no row for today, give the latest date shown and say it is not today's price.
4. data.gov.in also serves Agmarknet prices through an API that needs a free key from the user's own registration. Never invent a key; use it only if the user supplies one.
5. If the page is down, blocks the request, shows a captcha or has changed, tell the user, link https://agmarknet.gov.in and ask them to search there or try later.
6. Prices are indicative; tell the user to confirm with the market committee before selling.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's details after the task.

## Reply

Answer in the user's language, usually Telugu or English. First line: crop, market, date and modal price per quintal. Then the minimum and maximum, then the next action.

## Sources

https://agmarknet.gov.in
