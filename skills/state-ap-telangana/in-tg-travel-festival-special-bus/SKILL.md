---
name: in-tg-travel-festival-special-bus
description: Find festival special buses and trains between Hyderabad and AP for Sankranti or Dasara from TGSRTC, APSRTC and SCR (special bus, special train, Sankranti).
homepage: https://apsrtc.ap.gov.in
metadata:
  {
    "openclaw": { "emoji": "🎉", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["families", "migrants"],
        "evidence": "https://tgsrtc.telangana.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Festival special bus and train alert

## When to use

- "Sankranti special buses"
- "Sankranti ke liye special train hai kya?"
- "సంక్రాంతి స్పెషల్ బస్సులు ఉన్నాయా"

## What you need

The festival, the travel date, the origin and destination, and whether the user wants bus or train.

## Steps

1. Open https://tgsrtc.telangana.gov.in and https://apsrtc.ap.gov.in in the OpenClaw browser and look for the special services notice for the festival.
2. For trains open https://scr.indianrailways.gov.in and look for special train notices.
3. Read the dates, routes, boarding points and any extra fare or advance booking rule exactly as the notice states.
4. If no notice is published yet, say so and tell the user to check the linked pages later.
5. Never state a fare or date from memory.
6. If the user wants to book a bus ticket, show the service, date and fare and wait for approval before pressing any booking button.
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

https://tgsrtc.telangana.gov.in
https://apsrtc.ap.gov.in
https://scr.indianrailways.gov.in
