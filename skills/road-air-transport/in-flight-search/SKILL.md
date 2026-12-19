---
name: in-flight-search
description: Show the cheapest and fastest flights for a route and date from public search pages (cheapest flight, flight ticket price, Delhi to Goa, MakeMyTrip).
homepage: https://www.dgca.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🔎", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["nris", "salaried", "students"],
        "evidence": "https://www.dgca.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Compare flight prices

## When to use

- "Delhi to Goa cheapest flight in Jan"
- "Mumbai se Patna flight kitne ka hai"
- "Show morning flights Chennai to Kolkata next Friday"

## What you need

From, to, date, number of passengers, and preferences such as time of day, non-stop, or baggage.

## Steps

1. Open a public flight search page in the OpenClaw browser, such as Google Flights, MakeMyTrip or an airline's own site. There is no free official fare API, so read the pages as a user would. Read only; do not sign in or book.
2. Enter from, to, date and passengers. Read the airline, flight number, departure and arrival times, stops, duration and price for the top options.
3. Note what the price includes; many fares do not include check-in baggage or seats. Check the baggage line on the page.
4. List the cheapest, the fastest and the best-timed option. Say that prices change quickly and the airline site shows the final price.
5. If the user wants to book, tell them to book on the airline or site themselves. This skill does not book. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use. If the page is down, has changed, or does not show what you need, say so, link the official page and ask the user to check it there. Do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep passenger details.

## Reply

Answer in the user's language, short.
First line: the cheapest option with price, airline and time. Then the fastest and one more, in a short list.

## Sources

https://www.dgca.gov.in/
