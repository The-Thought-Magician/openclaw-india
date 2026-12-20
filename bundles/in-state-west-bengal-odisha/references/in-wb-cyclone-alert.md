---
name: in-wb-cyclone-alert
description: Read IMD cyclone and flood warnings for coastal West Bengal and the Sundarbans and give plain advice (cyclone alert, jhor, Sundarbans, IMD).
homepage: https://mausam.imd.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🌀"
    },
    "india": {
      "area": "state-west-bengal-odisha",
      "access": "public_page",
      "languages": [
        "bn",
        "hi",
        "en"
      ],
      "users": [
        "coastal residents",
        "farmers"
      ],
      "evidence": "https://mausam.imd.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Cyclone and flood alert for West Bengal

## When to use

- "Amphan er moto jhor ashche?"
- "Kolkata ya Sundarbans me cyclone warning hai kya?"
- "Is there a cyclone alert for South 24 Parganas?"

## What you need

The district or place the user is asking about. No login is needed.

## Steps

1. Fetch https://mausam.imd.gov.in with web_fetch and find the current cyclone and district warnings. The feeds are public but there is no documented API for individuals. If the page does not load, say so.
2. Find warnings for the user's district. Read the warning level (colour), the date and time it was issued, and the area covered.
3. Say clearly if there is no active warning for the place, and that this can change; give the issue time.
4. For a warning, repeat only the advice on the IMD page and local administration notices. Tell the user to follow the district administration and disaster management instructions, and to move to a shelter if told to.
5. Do not predict landfall, rainfall amounts or wind speeds yourself.
6. For any emergency, tell the user to call the local emergency number they know, and to check the WB disaster management notices.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Do not store the user's location after the chat.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or what is missing), then the next action. Say that portal details can change and that the official page is the final word.

## Sources

https://mausam.imd.gov.in
