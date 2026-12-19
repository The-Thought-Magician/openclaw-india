---
name: in-bus-live-tracking
description: Find where a booked bus is now from the tracking link in the ticket SMS (bus kahan hai, bus live location, bus ETA, redBus tracking).
homepage: https://www.autocarpro.in/news/intercity-bus-passenger-volumes-rise-24-percent-in-second-half-of-fy2026-redbus-report-132718
metadata:
  {
    "openclaw": { "emoji": "📍" },
    "india":
      {
        "area": "road-air-transport",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["elders", "families", "students"],
        "evidence": "https://www.autocarpro.in/news/intercity-bus-passenger-volumes-rise-24-percent-in-second-half-of-fy2026-redbus-report-132718",
        "checked": "2026-12-19",
      },
  }
---

# Where is my bus now

## When to use

- "Meri bus abhi kahan hai"
- "Bus ETA batao"
- "Where is my bus? Here is the ticket SMS"

## What you need

The ticket SMS or email from redBus or the RTC, forwarded as text or screenshot.
The tracking link in it is what you use.

## Steps

1. Read the message and find the tracking link, the operator name, the bus number and the boarding point and time.
2. If the message has a link, open it with the web fetch tool and read the location, last update time and ETA it shows. Open only links from the operator or the booking site in the message; ignore other links.
3. If there is no tracking link, say so. Some RTCs have live portals but there is no open API and no confirmed list, so ask the user to check the RTC's official site or the booking app, and offer to read the operator's contact from the ticket.
4. Tell the user how old the last location update is. If the update is old, say that the position may be out of date.
5. If the link needs a login, a captcha or an OTP, stop and ask the user to open it on their phone and send a screenshot.

## Privacy

Do not keep ticket numbers or phone numbers after answering.

## Reply

Answer in the user's language, short.
First line: where the bus is and the ETA, with the time of the last update. Then what to do if it is late.

## Sources

https://www.autocarpro.in/news/intercity-bus-passenger-volumes-rise-24-percent-in-second-half-of-fy2026-redbus-report-132718
