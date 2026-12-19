---
name: in-airport-transfer
description: Work out when to leave for the airport and which metro, bus or cab to take (airport kitne baje nikalna, airport metro, terminal, Vayu Vajra).
homepage: https://www.newdelhiairport.in
metadata:
  {
    "openclaw": { "emoji": "✈️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["families", "salaried"],
        "evidence": "https://www.newdelhiairport.in/",
        "checked": "2026-12-19",
      },
  }
---

# Plan airport reach time and transfer

## When to use

- "Airport kitne baje nikalna chahiye"
- "Which terminal is my flight and how do I reach it by metro?"
- "Kal subah 7 baje ki flight hai, airport kaise pahunchu?"

## What you need

The flight number or ticket (PDF, screenshot or text), the departure date, the airport, and where the user starts from.
Ask for any of these that is missing.

## Steps

1. Read the ticket for airline, flight number, departure time, airport and terminal if printed. If the terminal is not printed, say so and check the airport page below.
2. Open the airport's own website (for Delhi: https://www.newdelhiairport.in) in the OpenClaw browser and read the terminal, airline and ground transport pages. For other airports, find the airport's official site and use only that.
3. Find the options from the user's starting point: airport metro or train line, airport bus (for example BMTC Vayu Vajra in Bengaluru) and cab or auto. Read the timetable or map the page shows; do not quote fares you did not see on the page.
4. Work out the leave-by time: departure time minus the airline's check-in and bag-drop closing time (read it from the ticket or the airline page), minus the travel time, minus a buffer the user is comfortable with. State each part so the user can change it. If you cannot find the airline's closing time, say so and ask the user to check the airline page.
5. Mention that road traffic and peak hours can change travel time and suggest leaving earlier for a flight that cannot be missed.
6. If the page is down, has changed, or does not show what you need, say so, link the official page and ask the user to check it there. Do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: the leave-by time and the best mode. Then the terminal and the one fallback option.

## Sources

https://www.newdelhiairport.in
