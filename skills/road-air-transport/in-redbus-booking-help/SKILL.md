---
name: in-redbus-booking-help
description: Read a forwarded redBus, abhibus or RTC bus ticket SMS or email and give boarding point, seat, time and pickup contact (boarding point, bus ticket, TIN).
homepage: https://www.redbus.in
metadata:
  {
    "openclaw": { "emoji": "🚌" },
    "india":
      {
        "area": "road-air-transport",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["salaried", "students"],
        "evidence": "https://www.autocarpro.in/news/intercity-bus-passenger-volumes-rise-24-percent-in-second-half-of-fy2026-redbus-report-132718",
        "checked": "2026-12-19",
      },
  }
---

# Read a bus ticket

## When to use

- "Meri bus ka boarding point kya hai" (ticket forwarded)
- "Where do I board this bus?"
- "Is bus ticket mein seat number kya hai"

## What you need

The ticket SMS text, email text, PDF or screenshot from redBus, abhibus or a state RTC.
If the user sends only a ticket number, ask for the ticket or SMS.

## Steps

1. Read the ticket and pull out: operator, bus type, route, date, departure time, boarding point and landmark, pickup or conductor phone, seat numbers, passenger names, ticket number (TIN or PNR) and fare.
2. Say the boarding point exactly as printed and the reporting time if shown.
3. Mark anything missing as "not on the ticket"; do not guess a boarding time or phone.
4. For booking status, tell the user to open the operator's official booking site or app and enter the ticket number there; do not log in for them.
5. Offer to set reminders with `in-ticket-reminders` and to share the details with family.

## Privacy

Do not keep passenger names or phone numbers from the ticket.
Keep only route, date and ticket number if the user agrees to reminders.

## Reply

First line: route, date, departure time and boarding point.
Then seat, operator contact and ticket number.
End with "Want a reminder?".

## Sources

https://www.redbus.in
