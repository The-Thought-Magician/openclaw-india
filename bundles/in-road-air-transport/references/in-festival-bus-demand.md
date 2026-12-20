---
name: in-festival-bus-demand
description: Plan when to book buses for Diwali, Pongal or Eid and find special RTC services (festival bus, Diwali bus booking, special buses).
homepage: https://ksrtc.in
metadata:
  {
    "openclaw": { "emoji": "🎉", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["migrants", "salaried", "students"],
        "evidence": "https://www.autocarpro.in/news/intercity-bus-passenger-volumes-rise-24-percent-in-second-half-of-fy2026-redbus-report-132718",
        "checked": "2026-12-19",
      },
  }
---

# Festival rush planner for buses

## When to use

- "Diwali ke liye bus kab book kare"
- "Are there special buses for Pongal from Chennai?"
- "Eid ke time bus mein bhid kitni hogi?"

## What you need

The festival, the route, the travel date and the state RTC if the user prefers one.

## Steps

1. Find the RTC's booking window on its official site in the OpenClaw browser (for example https://ksrtc.in, https://www.tsrtconline.in, https://www.apsrtconline.in or https://www.upsrtc.com). Read how many days ahead booking opens. Do not quote it from memory.
2. Read the RTC's announcements or news page for special festival services on the route. If there is none, say so and check again closer to the date.
3. Say that demand for festival dates is usually high, so booking when the window opens is safer. The public report linked below covers bus volumes; use it only as background, not as a prediction for the route.
4. Suggest alternatives: travel a day before or after the peak, a train, or a morning bus.
5. Offer to book with `in-book-rtc-ticket` when the user is ready. If the page is down, has changed, or does not show what you need, say so, link the official page and ask the user to check it there. Do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: when to book. Then special services found, and the fallback.

## Sources

https://www.autocarpro.in/news/intercity-bus-passenger-volumes-rise-24-percent-in-second-half-of-fy2026-redbus-report-132718
https://ksrtc.in
