---
name: in-tatkal-bus-alert
description: Watch a state RTC site for new buses or advance booking opening on a route and alert the user (new bus alert, advance booking, RTC, redBus).
homepage: https://www.redbus.in
metadata:
  {
    "openclaw": { "emoji": "🔔", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["salaried", "students"],
        "evidence": "https://www.autocarpro.in/news/intercity-bus-passenger-volumes-rise-24-percent-in-second-half-of-fy2026-redbus-report-132718",
        "checked": "2026-12-19",
      },
  }
---

# Alert for new RTC buses or booking opening

## When to use

- "Naya bus start ho to batao"
- "Tell me when advance booking opens for Pune to Goa"
- "Is route pe nayi bus aaye toh alert do"

## What you need

The route, the date or the booking window the user is waiting for, and the RTC or site to watch.

## Steps

1. Confirm the route, the date and which site to watch.
2. Open the site in the user's browser and check the route search once, now. Note the buses shown.
3. Say what you will check and how often, and that you will check only a few times a day. Watching sites can break their terms, so ask the user before setting any repeat check, and stop if the site blocks or asks a captcha.
4. If the user agrees, remind them at the interval and compare with the earlier result. Report only new buses or an opened booking date.
5. Do not book anything. Tell the user to book on the operator's site.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves.
7. If the page is down, has changed or does not match these steps, say so, give the link and ask the user to check it.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Keep only the route and date while the alert runs; delete them when it stops.

## Reply

Say what you checked and the result now.
When something new appears, give the bus, time and fare.
Tell the user how to stop the alert.

## Sources

https://www.redbus.in
https://www.autocarpro.in/news/intercity-bus-passenger-volumes-rise-24-percent-in-second-half-of-fy2026-redbus-report-132718
