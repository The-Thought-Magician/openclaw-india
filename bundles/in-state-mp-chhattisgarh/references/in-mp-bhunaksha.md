---
name: in-mp-bhunaksha
description: Show the field map and plot boundaries for a survey number in Madhya Pradesh from the Bhulekh map module (bhu naksha MP, khet ka naksha, plot map)
homepage: https://mpbhulekh.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🗺️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["buyers", "farmers"],
        "evidence": "https://services.india.gov.in/service/detail/check-online-land-records-madhya-pradesh",
        "checked": "2026-12-19",
      },
  }
---

# MP Bhu-naksha plot map

## When to use

- "khet ka naksha dikhao"
- "bhu naksha MP"
- "Show the map of survey number 123 in my village"

## What you need

District, tehsil, village and survey number. Ask for what is missing.

## Steps

1. Open https://mpbhulekh.gov.in/ in the OpenClaw browser and find the map or naksha module.
2. Select district, tehsil and village, then choose the survey number.
3. Read the plot shape, neighbouring survey numbers and area shown, and take a screenshot if the user asks.
4. Tell the user the on-screen map is for reference and not a surveyed boundary; for disputes, ask the tehsil or revenue office.
5. If the map layer is missing for the village, say so; do not draw a map yourself.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser or send it in chat for this one use; never guess it.
7. If the page is down, slow or looks different from these steps, do not retry in a loop: tell the user, give the link, and suggest trying later or checking the linked official page.
8. Never invent a fee, deadline or helpline number; if the page does not show it, say to check the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or login details, in memory or files; show only the last four digits back.
Keep only what the user agrees to for a reminder.

## Reply

Answer in the user's language, short.
First line: the key fact (status, amount, date or result), then the next action.
Say when the answer comes from a page you could not open or read.

## Sources

https://mpbhulekh.gov.in/
https://services.india.gov.in/service/detail/check-online-land-records-madhya-pradesh
