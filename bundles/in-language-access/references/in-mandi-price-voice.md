---
name: in-mandi-price-voice
description: Tell today's mandi price of a crop in your language, as text or voice, from official daily market data (mandi bhav, tamatar ka bhav, agmarknet).
homepage: https://agmarknet.gov.in
metadata:
  {
    "openclaw": { "emoji": "🥬" },
    "india":
      {
        "area": "language-access",
        "access": "public_page",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["farmers", "traders"],
        "evidence": "https://news.microsoft.com/source/asia/features/with-help-from-next-generation-ai-indian-villagers-gain-easier-access-to-government-services/",
        "checked": "2026-12-19",
      },
  }
---

# Mandi prices spoken

## When to use

- "Aaj tamatar ka bhav"
- "Pune mandi mein pyaaz ka rate kya hai?"
- "Today's wheat price in Indore mandi."

## What you need

The crop, the state and mandi (market) or district. Ask for the missing ones. The data.gov.in API needs a free API key the user gets by registering at https://www.data.gov.in; if no key is set, say so and ask the user to add one.

## Steps

1. Read the daily price resource: https://www.data.gov.in/resource/current-daily-price-various-commodities-various-markets-mandi with web_fetch and the API key, filtering by state, district or market, and commodity.
2. Pull out: commodity, variety, market, arrival date, minimum, maximum and modal price. Prices are usually per quintal; say the unit shown on the resource.
3. If there is no record for today, give the latest date available and say it is not today's. Do not guess a price.
4. If the API is down or the key fails, point to https://agmarknet.gov.in and ask the user to check it there.
5. For voice, send the reply as a voice note with Bhashini text to speech if keys are set up (see https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding), otherwise as text.
6. Do not advise when to sell. Give the figures and the date.

## Privacy

Do not keep the API key in chat or files beyond the config. Do not keep the user's location.

## Reply

Reply in the user's language. First line: crop, mandi, modal price per quintal and the date. Then min and max. Then the source.

## Sources

https://www.data.gov.in/resource/current-daily-price-various-commodities-various-markets-mandi
https://agmarknet.gov.in
https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
