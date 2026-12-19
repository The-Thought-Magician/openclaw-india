---
name: in-ttd-crowd-wait-status
description: Report the current Tirumala darshan wait time, compartments filled and SSD token status (Tirumala bheed, TTD wait time, SSD, Tirupati rush)
homepage: https://tirupatibalaji.ap.gov.in
metadata:
  {
    "openclaw": { "emoji": "🛕", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "browser_login",
        "languages": ["te", "hi", "en"],
        "users": ["elders", "pilgrims"],
        "evidence": "https://www.oneindia.com/hyderabad/tirupati-darshan-ticket-new-timing-rule-what-devotees-must-know-about-this-change-8023049.html",
        "checked": "2026-12-19",
      },
  }
---

# Tirumala crowd and wait time

## When to use

- "Tirumala me aaj kitni bheed hai"
- "How long is the darshan wait at Tirumala now?"
- "ఈ రోజు తిరుమలలో రద్దీ ఎంత?"

## What you need

Nothing required. Ask which type of darshan the user plans (Rs 300 SED, free SSD token or sarva darshan).

## Steps

1. No API exists. Open the public status on https://tirupatibalaji.ap.gov.in in the browser and look for the live wait or compartment status.
2. Read the wait time, number of compartments filled and the SSD token status exactly as shown, with the time it was updated.
3. If the page does not show a live figure, say so. You may add that news reports typical waits of 2 to 4 hours on weekdays, 4 to 6 hours on weekends and 6 to 10 hours on festivals, as a rough guide only (source below).
4. Remind SSD and Rs 300 SED holders that entry is allowed only in the printed time slot.
5. If the page is down, shows a captcha, or looks different from these steps, stop, tell the user, and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first.
Current wait first, with the update time. Then a short tip for the user's darshan type.

## Sources

https://tirupatibalaji.ap.gov.in
https://www.oneindia.com/hyderabad/tirupati-darshan-ticket-new-timing-rule-what-devotees-must-know-about-this-change-8023049.html
