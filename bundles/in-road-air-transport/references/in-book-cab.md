---
name: in-book-cab
description: Book a cab or auto in the browser with the user's own login and stop for approval (cab book karo, Namma Yatri, Bharat Taxi, ONDC, auto).
homepage: https://nammayatri.in/
metadata:
  {
    "openclaw": { "emoji": "🚕", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "salaried", "women"],
        "evidence": "https://ondc.org/pages/public-transport.html",
        "checked": "2026-12-19",
      },
  }
---

# Book a cab or auto

## When to use

- "Cab book karo office tak"
- "Book an auto from my home to the metro station"
- "Kal subah 6 baje airport ke liye cab chahiye"

## What you need

The pickup place, the drop place, the time, the cab type, and which app the user is logged in to.
The user must already be signed in on their own machine.

## Steps

1. Open the app or site the user names, such as an ONDC-network app like Namma Yatri (https://nammayatri.in/) or Bharat Taxi, in the OpenClaw browser.
2. Enter the pickup and drop and choose the ride type. Read the fare estimate, the ride type and the pickup time.
3. Stop and show the user the pickup, drop, time, ride type, estimated fare and payment method. Wait for approval (see Approval).
4. After yes, press the booking button. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
5. Read back the driver name, vehicle number and the OTP shown in the app for starting the ride, only to the user.
6. If the page is down, has changed, or does not show what you need, say so, link the official page and ask the user to check it there. Do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's home address, saved places or ride history after the booking. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: booked or not, with pickup time and fare estimate. Then the driver and vehicle details.

## Sources

https://ondc.org/pages/public-transport.html
https://nammayatri.in/
