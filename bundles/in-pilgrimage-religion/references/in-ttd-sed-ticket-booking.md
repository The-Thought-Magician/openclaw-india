---
name: in-ttd-sed-ticket-booking
description: Walk through booking a TTD Rs 300 Special Entry Darshan slot with your approval for payment (Tirupati Rs 300 ticket, SED, Tirumala darshan booking)
homepage: https://tirupatibalaji.ap.gov.in
metadata:
  {
    "openclaw": { "emoji": "🎫", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "browser_login",
        "languages": ["te", "hi", "ta", "en"],
        "users": ["elders", "families", "nris", "salaried"],
        "evidence": "https://telanganatoday.com/heavy-demand-drives-competition-for-rs-300-darshan-tickets-ttd",
        "checked": "2026-12-19",
      },
  }
---

# Book Tirupati Rs 300 special entry darshan

## When to use

- "Tirupati darshan ticket book karna hai March ke liye"
- "తిరుమల 300 టికెట్ బుక్ చేయాలి"
- "Book Rs 300 darshan for 4 people on 15 March"

## What you need

Travel date, number of pilgrims, and for each: name, age, gender, photo ID type. The user's mobile number for OTP login on the TTD portal.

## Steps

1. Check the release time first with `in-ttd-release-calendar-alert`. About 6 lakh users hit the portal at once for the quota, so be ready before the time.
2. Open https://tirupatibalaji.ap.gov.in in the browser. The user logs in with mobile OTP.
3. Go to the Rs 300 Special Entry Darshan booking. Choose the date and slot, and the number of pilgrims.
4. Fill the pilgrim details from what the user gave. Ask for any missing field; never guess ID details.
5. Read back the date, slot, count and total amount. Stop at the payment page. Follow the Approval rule.
6. If it fails or shows "no slots", tell the user that TTD has said a failure does not always mean a system glitch. Suggest checking again at the next release.
7. If the page is down, shows a captcha, or looks different from these steps, stop, tell the user, and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first.
Booking status first (slot, date, amount), then next action. Remind them of the slot entry window.

## Sources

https://tirupatibalaji.ap.gov.in
https://telanganatoday.com/heavy-demand-drives-competition-for-rs-300-darshan-tickets-ttd
