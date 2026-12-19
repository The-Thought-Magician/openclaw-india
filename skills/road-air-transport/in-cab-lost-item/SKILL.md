---
name: in-cab-lost-item
description: Find the driver contact path through the cab app's lost-item flow (cab mein phone chhoot gaya, lost item, Ola, Uber, Rapido, Namma Yatri).
homepage: https://pib.gov.in/PressReleasePage.aspx?PRID=2159698
metadata:
  {
    "openclaw": { "emoji": "📱", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["salaried", "students"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2159698",
        "checked": "2026-12-19",
      },
  }
---

# Recover item left in a cab

## When to use

- "Cab mein phone chhoot gaya"
- "I left my bag in an Uber, how do I get it back?"
- "Ola mein charger bhool gaya"

## What you need

Which app and the ride (date, time, pickup and drop), and what was left.
The user must be signed in to the app.

## Steps

1. Open the ride in the app's ride history in the OpenClaw browser, or ask the user to open the app's help section if the app is mobile-only.
2. Find the lost-item or help option for that ride (names vary by app, for example Help, Lost item, Report an issue). Read the steps it shows.
3. If the app offers to connect to the driver, show the user the exact request, and wait for approval (see Approval) before sending it.
4. Tell the user to be reachable on their phone and to tell the driver where and when to meet. Suggest meeting in a public place.
5. If the app has no such option, tell the user to contact the app's support from its help page, with the ride details. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use. If the page is down, has changed, or does not show what you need, say so, link the official page and ask the user to check it there. Do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the driver's phone number or the ride details after the case. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: the next step to take in the app. Then what to say to the driver.

## Sources

https://pib.gov.in/PressReleasePage.aspx?PRID=2159698
