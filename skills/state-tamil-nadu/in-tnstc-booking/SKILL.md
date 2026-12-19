---
name: in-tnstc-booking
description: Search and book TNSTC and SETC bus tickets on the official portal (TNSTC, SETC, bus booking, Pongal bus, Chennai Madurai bus)
homepage: https://www.tnstc.in/OTRSOnline/
metadata:
  {
    "openclaw": {
      "emoji": "🚌",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "state-tamil-nadu",
      "access": "browser_login",
      "languages": [
        "ta",
        "en"
      ],
      "users": [
        "travellers"
      ],
      "evidence": "https://www.tnstc.in/OTRSOnline/",
      "checked": "2026-12-19"
    }
  }
---

# TNSTC bus ticket

## When to use

- "Chennai to Madurai bus book"
- "மதுரைக்கு பேருந்து"
- "Kal Coimbatore ke liye TNSTC bus dekho"
- "Pongal ku bus ticket venum"

## What you need

From and to places, travel date, number of passengers with names and ages, and seat preference.
The user logged in on their own machine.
Ask for anything missing.

## Steps

1. Open https://www.tnstc.in/OTRSOnline/ in the OpenClaw browser. Enter the from place, to place and date, and search.
2. Read the list: service type, departure and arrival times, fare, seats left. Show the best two or three matches for the user's need.
3. When the user picks one, choose the boarding point and seats. Booking needs a login: ask the user to log in themselves, including any OTP or captcha.
4. Fill passenger details exactly as the user gave them. Read the full summary back: route, date, time, seats, passengers, total fare.
5. Payment happens on the payment page by the user. After payment, read the ticket or booking number from the screen and offer to save the ticket.
6. If no service is shown, the site is down or the page has changed, say so. The site also lists a WhatsApp booking number: 9444018898; check it on the site before sharing it. Advance booking limits and refund rules are on the portal; check them there.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's login details, OTPs, ID numbers or phone numbers.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short.
Lead with the bus and time options or the booking status, then the next action. Never say a ticket is booked until the confirmation screen shows it.

## Sources

https://www.tnstc.in/OTRSOnline/
