---
name: in-ap-agri-epanta-crop-booking
description: Check whether your crop is booked in AP e-Panta (Karshak), needed for insurance and procurement (e-Panta, crop booking, e-crop, karshak).
homepage: https://karshak.ap.gov.in
metadata:
  {
    "openclaw": { "emoji": "🌱", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["farmers", "tenant farmers"],
        "evidence": "https://karshak.ap.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# AP e-Panta crop booking status

## When to use

- "e-Panta lo na crop booking"
- "Meri fasal e-Panta mein book hui ya nahi?"
- "Is my crop booked in e-Panta?"

## What you need

The farmer's survey number, village and season, plus any login the portal asks for. Ask for missing details.

## Steps

1. Open https://karshak.ap.gov.in in the OpenClaw browser and find the e-Panta crop booking status or search option. There is no API.
2. Enter only the fields the page asks for, such as district, mandal, village and survey number.
3. Read the crop name, extent, season and booking or verification status.
4. If the crop is not booked, explain that booking is done with the village agriculture staff, and ask the user to check the portal for the current process and last date. Do not state a deadline.
5. If a captcha or OTP appears, stop and ask the user to type it; never guess it. If the page is down, times out or looks different from this description, tell the user, share the link, and ask them to check the official page or try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's details after the task.

## Reply

Answer in the user's language. First line: crop, survey number and whether it is booked. Then extent and status, then the next action.

## Sources

https://karshak.ap.gov.in
