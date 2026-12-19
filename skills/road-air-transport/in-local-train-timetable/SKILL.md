---
name: in-local-train-timetable
description: Find the next local trains between two stations with timings and delay (local train time, next local, Mumbai local, Kolkata local, NTES).
homepage: https://enquiry.indianrail.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🚆", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en", "mr", "bn"],
        "users": ["salaried", "students"],
        "evidence": "https://enquiry.indianrail.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Next local train between two stations

## When to use

- "Dadar se Thane next local"
- "Howrah se Bandel local kab hai"
- "Next local from Churchgate to Borivali"

## What you need

The from station, the to station, and the time or "now".
Ask for the city if the station name is ambiguous.

## Steps

1. Open https://enquiry.indianrail.gov.in/ in the browser. This is the Indian Railways enquiry site; no login is needed for timetables.
2. Use the train-between-stations or live-status enquiry there. Enter the from and to station names or codes and the date.
3. Read the trains that suit the user's time: train name or number, departure, arrival and any running delay shown.
4. Say that platform numbers can change and the station display is final. Only report a platform if the page shows it.
5. m-Indicator and similar apps are unofficial; mention them only if the user asks, and do not scrape them.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves.
7. If the page is down, has changed or does not match these steps, say so, give the link and ask the user to check it. There is no official open API for local timetables.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's travel pattern after the reply.

## Reply

Give the next two or three trains: departure time, arrival time, delay.
Note that suburban data may be incomplete on the enquiry site.
Then offer a reminder.

## Sources

https://enquiry.indianrail.gov.in/
