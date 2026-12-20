---
name: in-metro-qr-ticket
description: Buy a metro QR ticket through the official WhatsApp bot or app with the user's UPI approval (Namma Metro ticket, DMRC WhatsApp, QR ticket).
homepage: https://www.delhimetrorail.com
metadata:
  {
    "openclaw": { "emoji": "📲", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en", "kn"],
        "users": ["salaried", "students", "women"],
        "evidence": "https://www.deccanherald.com/india/karnataka/bengaluru/now-namma-metro-tickets-available-on-nine-mobile-apps-3621119",
        "checked": "2026-12-19",
      },
  }
---

# Buy a metro QR ticket

## When to use

- "Metro ticket Hauz Khas se Dwarka"
- "Majestic to Indiranagar metro ticket"
- "Namma Metro ka QR ticket chahiye"

## What you need

The metro, the from and to stations and the number of passengers.
The user's phone with WhatsApp or a metro app, and their own UPI app.

## Steps

1. For Bengaluru, the BMRCL WhatsApp chatbot is 8105556677 and the report at https://www.deccanherald.com/india/karnataka/bengaluru/now-namma-metro-tickets-available-on-nine-mobile-apps-3621119 lists apps where Namma Metro tickets are sold. For Delhi, the DMRC WhatsApp number is 9650855800, but its ticketing is not verified here, so ask the user to confirm it on https://www.delhimetrorail.com first.
2. Tell the user the steps to follow in the chat or app: choose the stations and passengers, then pay by UPI.
3. If the user wants you to do it in the browser, open the official metro site, enter the stations and passenger count, and show the fare.
4. Show stations, passengers and fare, and wait for the user's yes. The user pays in their own UPI app.
5. After payment, tell the user to keep the QR ticket on screen for the gate.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves.
7. If the page is down, has changed or does not match these steps, say so, give the link and ask the user to check it.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep UPI IDs or phone numbers.
Never store full Aadhaar, PAN, bank account or card numbers.

## Reply

Fare and stations first, then what to do next.
If payment failed, say the money is usually refunded by the bank or metro; check the metro's official page for its refund rule.

## Sources

https://www.deccanherald.com/india/karnataka/bengaluru/now-namma-metro-tickets-available-on-nine-mobile-apps-3621119
https://www.delhimetrorail.com
