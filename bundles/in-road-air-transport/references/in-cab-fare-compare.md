---
name: in-cab-fare-compare
description: Compare fare estimates across Uber, Ola, Rapido, Namma Yatri and Bharat Taxi for one trip (cab rate, auto kitna lagega, fare estimate).
homepage: https://nammayatri.in
metadata:
  {
    "openclaw": { "emoji": "🚖", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en", "kn", "ta"],
        "users": ["salaried", "students", "women"],
        "evidence": "https://ondc.org/pages/public-transport.html",
        "checked": "2026-12-19",
      },
  }
---

# Compare auto and cab fares

## When to use

- "Airport tak ola uber ka kya rate hai"
- "Auto kitna lagega Majestic se Whitefield?"
- "Compare cab prices from my home to the office"

## What you need

Pickup, drop, time, and which apps the user is logged in to.
The user must be signed in on their own machine.

## Steps

1. Open each app the user has in the OpenClaw browser, for example Namma Yatri (https://nammayatri.in) and other ONDC-network apps. Uber has no public rider fare API, so only read it if the user is signed in; do not use any Uber URL you have not confirmed.
2. Enter the same pickup, drop and time on each app. Read the estimate for each ride type, and note whether the price includes tolls, surge or waiting.
3. Do not press any Book or Confirm button. This skill only reads estimates. If the user wants to book, use `in-book-cab`.
4. Put the results in a short list sorted by price, with ride type and the pickup time or wait if shown. Say that estimates change with demand.
5. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use. If the page is down, has changed, or does not show what you need, say so, link the official page and ask the user to check it there. Do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's saved addresses or ride history.

## Reply

Answer in the user's language, short.
First line: the cheapest option and its price. Then the others in a short list.

## Sources

https://ondc.org/pages/public-transport.html
https://nammayatri.in
