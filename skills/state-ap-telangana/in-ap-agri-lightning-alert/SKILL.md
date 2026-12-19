---
name: in-ap-agri-lightning-alert
description: Check lightning, cyclone and disaster alerts for an AP village from APSDMA public pages (lightning alert, cyclone, APSDMA, idi alert).
homepage: https://apsdma.ap.gov.in
metadata:
  {
    "openclaw": { "emoji": "⛈️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["coastal residents", "farmers"],
        "evidence": "https://www.deccanchronicle.com/southern-states/telangana/aps-mana-mitra-whatsapp-governance-platform-expands-to-offer-1126-govt-services-1969248",
        "checked": "2026-12-19",
      },
  }
---

# Lightning and cyclone alert for an AP village

## When to use

- "Idi alert emiti"
- "Mere gaon mein bijli ya cyclone ka alert hai kya?"
- "Any lightning alert for my village today?"

## What you need

The village, mandal and district. Ask for any that is missing.

## Steps

1. Open https://apsdma.ap.gov.in in the OpenClaw browser and look for current warnings, alerts or lightning information. The pages are public and have no documented API.
2. Find the entry for the user's district or mandal and read the alert type, time window and any advice shown.
3. Also point the user to the India Meteorological Department warnings at https://mausam.imd.gov.in for the same district.
4. AP's Mana Mitra WhatsApp service (9552300009) is reported to carry government services; tell the user to check whether it sends alerts. Do not claim it does.
5. If a captcha or OTP appears, stop and ask the user to type it; never guess it. If the page is down, times out or looks different from this description, tell the user, share the link, and ask them to check the official page or try later.
6. If no alert is shown, say so, and say this is not a guarantee of safety.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's details after the task.

## Reply

Answer in the user's language, very short. First line: alert yes or no for the village and the time window. Then safety advice shown on the page, then the source.

## Sources

https://apsdma.ap.gov.in
https://mausam.imd.gov.in
https://www.deccanchronicle.com/southern-states/telangana/aps-mana-mitra-whatsapp-governance-platform-expands-to-offer-1126-govt-services-1969248
