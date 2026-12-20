---
name: in-ap-transport-apsrtc-ticket-status
description: Check APSRTC bus services, timings, booking and ticket status on the official site (APSRTC, bus timings, Vijayawada Hyderabad bus, ticket PNR).
homepage: https://apsrtconline.in
metadata:
  {
    "openclaw": { "emoji": "🚌", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["commuters"],
        "evidence": "https://www.thehansindia.com/andhra-pradesh/mana-mitra-whatsapp-platform-crosses-50-lakh-users-1045599",
        "checked": "2026-12-19",
      },
  }
---

# APSRTC bus timings and ticket status

## When to use

- "APSRTC bus Vijayawada Hyderabad timings"
- "Hyderabad se Vijayawada ki bus ka time batao"
- "Check my APSRTC ticket status"

## What you need

Origin, destination and travel date, or the ticket number. Ask for any that is missing.

## Steps

1. Open https://apsrtconline.in in the OpenClaw browser and use the service search for the route and date.
2. Read the service types, departure and arrival times, fare and seats shown.
3. For ticket status, the user must log in; there is no public API. Ask them to log in and type any OTP or captcha, then read the ticket details.
4. Do not state timings or fares from memory.
5. If a captcha or OTP appears, stop and ask the user to type it; never guess it. If the page is down, times out or looks different from this description, tell the user, share the link, and ask them to check the official page or try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's details after the task.

## Reply

Answer in the user's language. First line: the best matching service, departure time and fare. Then the other options, then the next action.

## Sources

https://apsrtconline.in
