---
name: in-cg-bhunaksha
description: Show the cadastral map of a Chhattisgarh plot or khet on Bhunaksha (khet ka naksha CG, bhu naksha, plot map, khasra map).
homepage: https://bhunaksha.cg.nic.in/
metadata:
  {
    "openclaw": { "emoji": "🗺️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["buyers", "farmers"],
        "evidence": "https://informatics.nic.in/files/websites/october-2025/chhattisgarh.php",
        "checked": "2026-12-19",
      },
  }
---

# CG Bhunaksha plot map

## When to use

- "khet ka naksha CG"
- "mere khasra ka map dikhao"
- "Show the plot map for my village in Durg"

## What you need

District, tehsil, village and plot or khasra number. Ask for what is missing.

## Steps

1. Open https://bhunaksha.cg.nic.in/. There is no official API for individuals; use the browser only.
2. Select district, tehsil, village, then the plot number from the list or the map.
3. Read the plot number, area and neighbouring plots shown, and take a screenshot of the map for the user.
4. Tell the user the map is for reference and the Bhuiyan record is the ownership record; offer `in-cg-bhuiyan-khasra`.
5. If a captcha appears, ask the user to type it or send it in chat for this one use. If the page is down, shows an error or has changed from these steps, say so, do not guess, and point the user to the linked official page to try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or OTPs, in memory or files; show only the last four digits back.
Keep only what the user agrees to for reminders.

## Reply

Reply in the user's language, short: plot number and area first, then the map screenshot, then the next action.

## Sources

https://bhunaksha.cg.nic.in/
https://informatics.nic.in/files/websites/october-2025/chhattisgarh.php
