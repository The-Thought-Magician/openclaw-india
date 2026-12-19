---
name: in-waitlist-backup-bus
description: When a train ticket is waitlisted, check the PNR and look for bus or flight options (WL, RAC, PNR status, Tatkal, redBus, backup plan).
homepage: https://www.indianrail.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚌", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["migrants", "students"],
        "evidence": "https://www.autocarpro.in/news/intercity-bus-passenger-volumes-rise-24-percent-in-second-half-of-fy2026-redbus-report-132718",
        "checked": "2026-12-19",
      },
  }
---

# Waitlisted train, find a backup bus

## When to use

- "Train WL hai bus mein jaana padega"
- "My ticket is still waitlisted, what are my bus options?"
- "WL 12 hai, confirm hoga ya bus dekhun?"

## What you need

The PNR number, or the ticket PDF or SMS.
The date, the from and to places, and the latest the user can leave or arrive.
If a state transport corporation or bus app is preferred, ask which.
No API exists for this; the browser is used on the user's own machine.

## Steps

1. Get the PNR. If only a ticket is sent, read it with the `in-train-ticket-read` skill. Use `in-pnr-status` if it is installed.
2. Open https://www.indianrail.gov.in in the OpenClaw browser and use the PNR enquiry option.
   Enter the PNR. Ask the user to type the captcha or send it in chat for this one use.
3. Read the booking status and current status for each passenger (CNF, RAC, WL with number) and the chart status.
   If it is already confirmed, say so and stop.
4. If WL or RAC remains and the chart is prepared or near, tell the user the chance is low and a backup is wise. Say this is a judgement, not a promise.
5. Ask the user for the date and the places, then open the state transport corporation's site or a bus search page the user names.
   Do not use a site the user has not agreed to.
   Read bus type, departure, arrival, fare and seats left.
6. Show two or three options. For a long trip, suggest checking flights on the airline's own site.
7. Do not cancel the train ticket for the user. Cancelling and refund rules are on https://www.irctc.co.in; tell the user to check the current rules there.
8. If a page is down, changed or blocks the browser, say so and give the link for the user to open.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep passenger names, ID numbers or phone numbers from the ticket.
Keep only the PNR, route and date, and only if the user agrees.

## Reply

Reply in the user's language.
First line: the train status now (for example WL 12 or CNF).
Then the best two or three backup options with time and fare.
End with the next action, for example "Shall I open the bus booking page for you?".

## Sources

https://www.indianrail.gov.in
https://www.irctc.co.in
https://www.autocarpro.in/news/intercity-bus-passenger-volumes-rise-24-percent-in-second-half-of-fy2026-redbus-report-132718
