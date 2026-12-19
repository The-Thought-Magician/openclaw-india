---
name: in-tg-transport-tgsrtc-bus-track
description: Find a TGSRTC bus route, timing and fare in Hyderabad or Telangana, with live location where shown (TGSRTC, bus tracking, Secunderabad, Mehdipatnam).
homepage: https://tgsrtcbus.in
metadata:
  {
    "openclaw": { "emoji": "🚍", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en", "hi", "ur"],
        "users": ["commuters", "students", "women"],
        "evidence": "https://tgsrtcbus.in",
        "checked": "2026-12-19",
      },
  }
---

# TGSRTC live bus tracking and fare

## When to use

- "Secunderabad nunchi Mehdipatnam bus"
- "bus eppudu osthundi"
- "Secunderabad se Mehdipatnam bus kaun si hai?"
- "బస్సు ఎప్పుడు వస్తుంది"

## What you need

The start and destination, the time of travel, and the route number if the user knows it.

## Steps

1. Open https://tgsrtcbus.in in the OpenClaw browser. There is no official public API.
2. Search by origin and destination, or by route number. Read the route numbers, timings and fare the page shows.
3. If the page offers live location for a bus, open it and report the position as shown, with the time of the last update.
4. Say plainly that live data may be delayed or missing; do not promise an arrival time.
5. If a captcha or OTP appears, ask the user to type it in the browser themselves, or to send it in chat for this one use.
6. If the user wants to book a ticket, show the details and wait for approval before pressing any booking button.
7. If the page is down, slow or shows a maintenance notice, stop, tell the user it is an outage on the official side, and suggest trying again later.
8. If the page layout or field names differ from these steps, do not guess; tell the user what the page shows now and point to the linked official page.

## Approval

"Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use."

## Privacy

Do not keep personal details from the user's documents or the portal pages after the answer.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits.

## Reply

Answer in the user's language, in Telugu, Hindi or English as they wrote.
Put the key fact first (status, amount, date or answer), then the next action.
Keep it short.

## Sources

https://tgsrtcbus.in
