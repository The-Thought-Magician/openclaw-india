---
name: in-monsoon-status
description: Say when the monsoon reaches your state and how rainfall compares with normal using IMD and Open-Meteo (monsoon kab aayega, onset, rainfall vs normal, IMD)
homepage: https://mausam.imd.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🌧️" },
    "india":
      {
        "area": "local-environment",
        "access": "document",
        "languages": ["hi", "en", "ml"],
        "users": ["everyone", "farmers"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=1641501",
        "checked": "2026-12-19",
      },
  }
---

# Monsoon onset tracker

## When to use

- "monsoon kab aayega mere shehar me?"
- "Rainfall so far vs normal in Kerala"
- "Has the monsoon arrived in Mumbai?"

## What you need

The state or city and the question: onset date, rainfall so far or the next few days.

## Steps

1. Ask for the state or city.
2. Open IMD at https://mausam.imd.gov.in/ and read the monsoon section: onset and progress, the northern limit and rainfall departure from normal. IMD has no API; if the page cannot be read, ask for a screenshot.
3. For local rain, fetch the precipitation forecast from Open-Meteo https://open-meteo.com/en/docs with web_fetch for the city's latitude and longitude, and read the daily totals.
4. Say clearly which figures are IMD observations and which are model forecasts.
5. If the monsoon has not yet reached the state, say what IMD currently shows and that the dates can change.
6. If a page is down, link it and say to check later.

## Privacy

Do not keep the user's location after the answer.

## Reply

Reply in the user's language (Hindi, Malayalam or English).
First line: onset status for the place and rainfall against normal.
Then the next days' outlook.

## Sources

https://mausam.imd.gov.in/
https://open-meteo.com/en/docs
