---
name: in-web-checkin
description: Do airline web check-in with your PNR and save the boarding pass after you approve (IndiGo, Air India, web check in, boarding pass, seat, PNR).
homepage: https://www.dgca.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🛫", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "salaried"],
        "evidence": "https://www.dgca.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Web check-in and boarding pass

## When to use

- "IndiGo web check in karo PNR ABC123"
- "Do my web check-in and save the boarding pass"
- "Flight ka boarding pass chahiye, seat aage wali dena"

## What you need

The airline name, the booking reference (PNR) and the passenger's last name, or the e-ticket email or PDF.
The seat choice, if the user has one, and whether it is free or paid.
Do not ask for card details.

## Steps

1. Read the e-ticket if sent: airline, PNR, flight number, date, departure time, passengers.
   If the flight is within the last few hours before departure, warn that check-in may have closed and the airport counter may be needed.
2. Find the airline's own web check-in page. Use the link in the user's ticket email.
   Do not use a link from a search ad or a third-party site. If there is no link, ask the user for the official airline website.
3. Open it in the OpenClaw browser. Enter the PNR and last name. Ask the user to type any captcha or OTP, or send it in chat for this one use.
4. Review the booking shown: names, flight, date. If anything differs from the ticket, stop and tell the user.
5. Seat: pick the free seat the user asked for. If the page shows a fee for a seat or add-on, do not accept it; tell the user the amount shown.
6. Show the user the final check-in summary and wait for the yes (see Approval). Then submit.
7. Save the boarding pass PDF to the folder the user names and tell them the file name.
   If the page offers an email or SMS copy, send it only to the user's own contact on their yes.
8. If the page is down, changed or blocks the browser, say so and tell the user to use the airline's app or the airport check-in counter. For rules and passenger rights, point to https://www.dgca.gov.in/ .

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep passport, Aadhaar or other ID numbers, or phone numbers, from the ticket.
Keep only the PNR, flight and date if the user agrees to a reminder.
Show other ID numbers only as their last four digits.

## Reply

Reply in the user's language.
First line: checked in or not, with flight, date and seat.
Then the boarding pass file name and the gate or reporting-time note shown on it.
End with the next action, for example "Want a reminder to reach the airport on time?".

## Sources

https://www.dgca.gov.in/
