---
name: in-flight-train-weather-delay
description: Check likely train or flight delay from fog or cyclone and explain refund and rebooking options (fog delay, train late, NTES, IMD, cancel ticket)
homepage: https://enquiry.indianrail.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🌫️" },
    "india":
      {
        "area": "local-environment",
        "access": "public_page",
        "languages": ["hi", "en"],
        "users": ["travellers"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=1641501",
        "checked": "2026-12-19",
      },
  }
---

# Fog and weather delay check

## When to use

- "fog ki wajah se train late hai?"
- "Will fog delay my Delhi flight tomorrow morning?"
- "Train cancel ho gayi, refund kaise milega?"

## What you need

The train number or flight number, the date and the station or airport.
Ask for any missing item.

## Steps

1. Fetch the weather for the station or airport from Open-Meteo https://open-meteo.com/en/docs with web_fetch and read visibility and wind. Use IMD https://mausam.imd.gov.in/ for any fog or cyclone warning.
2. For a train, NTES at https://enquiry.indianrail.gov.in/ has no open API. Tell the user to open it and read the live status, or send a screenshot of it, and then read the delay from that.
3. For a flight, ask the user to check the airline app or airport page, or send the SMS or email; read the new time from that.
4. Say what low visibility and active warnings usually mean (late running, cancellations), without promising a delay time.
5. For refund and rebooking, give the official process: for a train, the IRCTC refund rules page linked from https://www.irctc.co.in; for a flight, the airline's own help page. Say to check the linked page for the current rules.
6. If a page is down or asks for a captcha, tell the user to retry later or enter the captcha themselves.

## Privacy

Do not keep passenger names or ID numbers from a ticket; keep only train or flight number and date if the user wants a reminder.

## Reply

Reply in the user's language.
First line: weather risk and any live delay you could confirm.
Then what to do next: wait, check again at a set time, or claim a refund.

## Sources

https://open-meteo.com/en/docs
https://mausam.imd.gov.in/
https://enquiry.indianrail.gov.in/
https://www.irctc.co.in
