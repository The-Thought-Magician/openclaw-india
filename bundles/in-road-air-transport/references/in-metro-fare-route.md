---
name: in-metro-fare-route
description: Get metro route, fare, interchange and last train time between two stations (Delhi Metro fare, Namma Metro, last metro, Rajiv Chowk to Noida).
homepage: https://www.delhimetrorail.com
metadata:
  {
    "openclaw": { "emoji": "🚇", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["salaried", "students", "women"],
        "evidence": "https://ondc.org/pages/public-transport.html",
        "checked": "2026-12-19",
      },
  }
---

# Metro route, fare and last train

## When to use

- "Rajiv Chowk se Noida kitna kiraya"
- "Last metro kab hai"
- "Metro fare from MG Road to Indiranagar"

## What you need

The city, the from station and the to station.
For last train, also ask the day (weekday, Sunday or holiday).

## Steps

1. For Delhi open https://www.delhimetrorail.com; for Bengaluru open https://english.bmrc.co.in. Both are public and need no login.
2. Use the route and fare planner there: enter the from and to stations and read the route, number of stations, interchange station, travel time and fare.
3. For last train, read the first and last train timings for that line and station on the same site.
4. Other cities: ask the user which metro and use its official site; do not guess a link. Delhi's open transit data moved to https://delhi.transportstack.in, but do not rely on it for fares.
5. If the page is down, has changed or does not match these steps, say so, give the link and ask the user to check it.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's trips.

## Reply

Answer first: fare and journey time, then the route with interchange.
Give the last train time with the note that it varies by station and day.
Say to check the metro site for changes.

## Sources

https://www.delhimetrorail.com
https://english.bmrc.co.in
https://ondc.org/pages/public-transport.html
https://delhi.transportstack.in
