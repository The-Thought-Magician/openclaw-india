---
name: in-trip-itinerary
description: Combine forwarded train, bus, flight and cab tickets into one dated trip plan with reminders (trip itinerary, multi-leg trip, yatra plan).
homepage: https://www.redbus.in
metadata:
  {
    "openclaw": { "emoji": "🗺️" },
    "india":
      {
        "area": "road-air-transport",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["families", "nris", "tourists"],
        "evidence": "https://www.autocarpro.in/news/intercity-bus-passenger-volumes-rise-24-percent-in-second-half-of-fy2026-redbus-report-132718",
        "checked": "2026-12-19",
      },
  }
---

# Build a trip itinerary

## When to use

- "Meri poori trip ka plan banao"
- "Combine my train and flight tickets into one itinerary"
- "Make a day-wise plan from these tickets"

## What you need

All the tickets as PDFs, screenshots, email or SMS text, in any order.
Ask for any leg that seems to be missing, such as the last stretch home.

## Steps

1. Read each ticket and pull out: mode, from and to, date, departure and arrival time, booking reference and boarding point.
2. Sort the legs by date and time and put them in one list.
3. Check the gaps: flag a tight connection (for example under two hours between a train arrival and a flight), a missing leg, or a date clash.
4. Show the plan to the user and ask what to change.
5. Offer reminders per leg and set them only after the user says yes; see `in-ticket-reminders`.

## Privacy

Do not keep passenger names, passport or ID numbers, or phone numbers.
Keep only the plan if the user asks.

## Reply

Reply with a dated list, one line per leg: date, time, mode, from to.
Then the flagged gaps.
End with "Want reminders?".

## Sources

https://www.redbus.in
https://www.autocarpro.in/news/intercity-bus-passenger-volumes-rise-24-percent-in-second-half-of-fy2026-redbus-report-132718
