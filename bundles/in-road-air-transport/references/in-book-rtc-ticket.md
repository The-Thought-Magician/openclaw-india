---
name: in-book-rtc-ticket
description: Book a state RTC bus ticket in the browser after the user approves fare and payment (KSRTC, TSRTC, APSRTC, UPSRTC, bus ticket book karo).
homepage: https://ksrtc.in
metadata:
  {
    "openclaw": { "emoji": "🚌", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en", "kn", "ta", "te"],
        "users": ["families", "salaried", "students"],
        "evidence": "https://www.outlookbusiness.com/industry/two-thirds-of-people-find-govt-buses-value-for-money-study",
        "checked": "2026-12-19",
      },
  }
---

# Book an RTC bus ticket

## When to use

- "Book 2 seats Bengaluru to Mysuru KSRTC Saturday morning"
- "KSRTC ticket book karo"
- "Mere mummy ke liye Lucknow se Gorakhpur bus ticket book karo"

## What you need

From, to, date, number of seats, each traveller's name, age and gender, a phone number for the ticket, and which RTC.
For a parent or relative, use that person's details.

## Steps

1. Pick the RTC that runs the route and open its booking site in the OpenClaw browser: https://ksrtc.in, https://www.tsrtconline.in, https://www.apsrtconline.in or https://www.upsrtc.com. The user must be signed in.
2. Enter from, to and date and read the list of services: time, bus type, fare and seats left.
3. Show the user two or three choices and let them pick. Then choose seats and boarding point and fill the traveller details exactly as given.
4. Stop and show the full summary: route, date, time, bus type, seats, travellers, boarding point and total fare. Wait for approval (see Approval).
5. After yes, go to payment. The user pays on the site themselves. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
6. Read the ticket number from the confirmation page and offer to save the ticket to chat.
7. If the page is down, has changed, or does not show what you need, say so, link the official page and ask the user to check it there. Do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Keep traveller names and phone numbers only for this booking. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: booked or not, with route, date and time. Then seats, ticket number and boarding point.

## Sources

https://ksrtc.in
https://www.tsrtconline.in
https://www.apsrtconline.in
https://www.upsrtc.com
