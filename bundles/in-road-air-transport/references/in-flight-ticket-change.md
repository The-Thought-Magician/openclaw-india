---
name: in-flight-ticket-change
description: Work out the fee to cancel or reschedule a flight and prepare the request on the airline site for approval (flight date change, cancel flight, change fee).
homepage: https://www.dgca.gov.in
metadata:
  {
    "openclaw": { "emoji": "🔁", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["salaried", "students"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2159698",
        "checked": "2026-12-19",
      },
  }
---

# Change or cancel a flight

## When to use

- "Flight ki date change karni hai"
- "Cancel my flight and tell me the refund"
- "How much will it cost to move my flight to Sunday?"

## What you need

The booking (PNR and last name) or the ticket, the new date if changing, and the airline.
The user must sign in to the airline's Manage Booking page.

## Steps

1. Read the ticket for airline, fare type, date and the fare rules printed on it.
2. Open the airline's Manage Booking page in the OpenClaw browser. The user signs in or enters the PNR and last name. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
3. Choose Change or Cancel and read the fee, any fare difference and the refund or credit shown. Do not quote a fee from memory; the page's amount is final.
4. Stop and show the user the details: old and new flight, fee, fare difference, total and refund. Wait for approval (see Approval).
5. After yes, confirm. For payment, the user pays on the site. Read the new booking confirmation.
6. If the airline cancelled or changed the flight itself, the rules differ; point to `in-flight-delay-compensation`. If the page is down, has changed, or does not show what you need, say so, link the official page and ask the user to check it there. Do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the PNR or passenger details after the change. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: the fee and the refund or extra to pay. Then done or waiting for approval.

## Sources

https://pib.gov.in/PressReleasePage.aspx?PRID=2159698
https://www.dgca.gov.in
