---
name: in-od-bhunaksha
description: Show the Odisha cadastral map for a plot on Bhu-Naksha and share the map image (Bhunaksha, plot map, naksha, jami map).
homepage: https://bhunakshaodisha.nic.in
metadata:
  {
    "openclaw": { "emoji": "📐", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["or", "hi", "en"],
        "users": ["property buyers", "rural"],
        "evidence": "https://bhunakshaodisha.nic.in",
        "checked": "2026-12-19",
      },
  }
---

# Odisha Bhu-Naksha plot map

## When to use

- "plot map dekha"
- "Mo jami ra naksha dekhao, village ra plot number diye"
- "Show the cadastral map of my Odisha plot"

## What you need

District, tahasil, village and plot number. Ask for any that are missing.

## Steps

1. Open https://bhunakshaodisha.nic.in in the OpenClaw browser.
2. Select district, tahasil and village from the lists, then find the plot by plot number.
3. Wait for the map to draw and zoom to the plot. If a captcha or OTP appears, ask the user to type it themselves.
4. Capture the map view with the plot highlighted and send it to the user. Read out plot number and area if shown.
5. If the map does not load, try another village once. If the village is missing, say it may not be mapped yet.
6. If the page is down, times out or looks different from this description, tell the user, give the link and ask them to try later; do not guess values.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep names, ID numbers or application details after the answer unless the user asks for a reminder.

## Reply

Reply in the user's language (Odia, Hindi or English), short.
Send the map image first, then plot number and area. Say the map is for reference and the Bhulekh record is the legal record of rights.

## Sources

https://bhunakshaodisha.nic.in
