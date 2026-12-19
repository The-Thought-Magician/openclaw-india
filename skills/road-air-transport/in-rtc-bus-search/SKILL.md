---
name: in-rtc-bus-search
description: Find state RTC and private buses between two towns with timings, fares and bus type (RTC bus, redBus, APSRTC, TGSRTC, KSRTC, MSRTC, Volvo, sleeper).
homepage: https://www.redbus.in
metadata:
  {
    "openclaw": { "emoji": "🔎", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en", "te", "mr"],
        "users": ["families", "salaried", "students"],
        "evidence": "https://www.autocarpro.in/news/intercity-bus-passenger-volumes-rise-24-percent-in-second-half-of-fy2026-redbus-report-132718",
        "checked": "2026-12-19",
      },
  }
---

# Find buses between two towns

## When to use

- "Pune se Nashik ki bus kitne baje hai"
- "Hyderabad to Vijayawada AC bus tomorrow night"
- "Volvo ya sleeper, kaunsi bus better hai"

## What you need

The from town, the to town, the date, and any preference (AC, sleeper, seater, time of day).

## Steps

1. Open https://www.redbus.in in the browser and search the route and date. This is read-only; do not log in.
2. For state buses, also check the official RTC site: https://www.apsrtconline.in, https://www.tsrtconline.in, https://tgsrtc.telangana.gov.in, https://ksrtc.in, https://msrtc.maharashtra.gov.in or https://www.upsrtc.com, whichever fits the state.
3. Read for each bus: operator, bus type, departure and arrival, fare and seats left.
4. If asked to compare bus types, compare only what the results show (fare, time, type).
5. Do not book. If the user wants to book, tell them to use the operator's site or app.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves.
7. If the page is down, has changed or does not match these steps, say so, give the link and ask the user to check it. redBus's API is partner-only, so use the web pages only.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's search history after the reply.

## Reply

List the three or four best matches: time, type, fare.
Say the fares and seats can change and the site shows the latest.

## Sources

https://www.redbus.in
https://www.apsrtconline.in
https://www.tsrtconline.in
https://tgsrtc.telangana.gov.in
https://ksrtc.in
https://msrtc.maharashtra.gov.in
https://www.upsrtc.com
