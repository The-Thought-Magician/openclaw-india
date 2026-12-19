---
name: in-upsrtc-bus
description: Find UPSRTC roadways bus options between two UP towns and explain concession passes (UP roadways, UPSRTC, bus ticket, bus pass)
homepage: https://www.upsrtc.com/
metadata:
  {
    "openclaw": { "emoji": "🚌", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["drivers", "rural", "students", "urban"],
        "evidence": "https://parivahan.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Find a UPSRTC bus between two UP towns

## When to use

- "Lucknow se Gorakhpur bus"
- "Kal subah Kanpur ke liye roadways bus kab hai?"
- "How do I get a student bus pass in UP?"

## What you need

From town, to town and travel date. Ask for any that are missing.
Booking needs the user's own login on the UPSRTC site.

## Steps

1. Open https://www.upsrtc.com/ in the browser and use the bus search or booking section.
2. Enter the from town, to town and date, then read the service list: departure time, bus type, fare and seats left.
3. If the user wants a concession or pass, find the concession or notices page on the same site and read out the conditions as written. Do not state concession amounts from memory.
4. If the site asks for login, OTP or captcha, ask the user to do it themselves. If the site is down or the layout changed, give the link and say to check it.
5. Stop at the seat or fare summary. Do not start a payment.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep passenger names, phone numbers or ID numbers after the search.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Hinglish or Hindi. First line: the earliest suitable bus and its fare. Then two or three more options. End with the booking link.

## Sources

https://www.upsrtc.com/
https://parivahan.gov.in/
