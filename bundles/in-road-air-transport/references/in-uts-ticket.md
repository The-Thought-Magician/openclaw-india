---
name: in-uts-ticket
description: Guide to buy an unreserved or season ticket for local trains on the UTS app (UTS ticket, Mumbai local pass, unreserved ticket, season ticket).
homepage: https://www.utsonmobile.indianrail.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚉", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en", "mr", "bn", "ta"],
        "users": ["gig workers", "salaried", "students"],
        "evidence": "https://enquiry.indianrail.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Local train and unreserved ticket on UTS

## When to use

- "Mumbai local ka pass kaise banaye"
- "How do I buy an unreserved train ticket on UTS?"
- "Local train ka ticket mobile pe kaise len"

## What you need

The from and to stations, the class, and whether it is a single ticket or a season pass.
The user's UTS app login and their own payment app.

## Steps

1. The route is the UTS mobile app. The website https://www.utsonmobile.indianrail.gov.in returned 404 on 2026-12-19, so do not send the user there.
2. Tell the user to open the UTS app, log in, choose ticket type (journey or season), and enter the stations and class.
3. Check the route and times on https://enquiry.indianrail.gov.in/ if the user needs them.
4. The user pays in the app with their own payment method. Tell them never to share an OTP or UPI PIN with anyone, including you.
5. Tell the user to keep the ticket or its QR ready, and to follow the railway's rules on how close to the station the ticket may be booked, as shown in the app.
6. For a student concession or a season pass renewal, see `in-season-ticket-renew`.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep UTS login details, OTPs or payment details.
Never store full Aadhaar, PAN, bank account or card numbers.

## Reply

Give the shortest route first: open the UTS app, choose the ticket, pay.
Then the documents or details to keep ready.

## Sources

https://enquiry.indianrail.gov.in/
