---
name: in-temple-timings-lookup
description: Find a temple's opening hours, aarti times and dress code from its official trust site (mandir timing, darshan time, aarti, dress code)
homepage: https://www.incredibleindia.gov.in
metadata:
  {
    "openclaw": { "emoji": "🛕", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "travellers"],
        "evidence": "https://www.incredibleindia.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Temple timings and dress code

## When to use

- "Mahakal ka darshan time kya hai"
- "Kashi Vishwanath mandir me kaun sa dress code hai?"
- "What time does the evening aarti start at this temple?"

## What you need

The temple name and city, and the date the user plans to visit. Festival days change timings.

## Steps

1. Find the temple trust's own official website. Start from the temple name; if unsure which site is official, use the Incredible India page https://www.incredibleindia.gov.in to find the temple, and prefer a site ending in gov.in, nic.in or the trust's own domain.
2. There is no API. Open the page in the browser and find the darshan timing, aarti timing, entry rules and dress code.
3. Read the date on the page. If the timings are old or marked for a festival, say so.
4. Give timings only from the official page. If it is not stated, say "not on the official page, check with the temple office".
5. Warn that timings change on festivals, eclipses and special days.
6. If the site is down, has a captcha or has changed, say so and give the link. Do not use random blogs or social posts as the answer.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first.
Opening hours and aarti times first, then dress code, then a note to confirm on the day.

## Sources

https://www.incredibleindia.gov.in
