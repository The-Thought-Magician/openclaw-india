---
name: in-ration-shop-locator
description: Find the nearest fair price shop, its hours and whether stock has arrived using state PDS portals or the Mera Ration app (ration dukan, FPS locator).
homepage: https://nfsa.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📍", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["rural", "urban-poor"],
        "evidence": "https://www.drishtiias.com/daily-updates/daily-news-analysis/mera-ration-mobile-app-launched",
        "checked": "2026-12-19",
      },
  }
---

# Nearest ration shop and stock

## When to use

- "najdeeki rashan dukan"
- "is mahine ka rashan dukan par aaya kya"
- "Where is my nearest fair price shop?"

## What you need

State, district, block or village or PIN code, and the user's ration card number if the portal asks.
There is no national API.

## Steps

1. Open https://nfsa.gov.in/ and go to the user's state PDS portal, or ask the user to open the Mera Ration app.
2. Find the fair price shop list or locator; pick the state, district, block and village.
3. Read the shop name, address and dealer details shown. Show opening hours or stock only if the portal states them.
4. Ask the user to type any captcha or OTP.
5. If stock is not shown, say the portal does not show it and suggest calling or visiting the shop, or the block supply office.
6. If the portal is down, give the link and ask the user to retry later.
7. If a captcha, OTP or login screen appears, stop and ask the user to enter it themselves. If the page is down, shows an error or no longer matches these steps, say so, do not guess, and send the user to the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep ration card, application or enrolment numbers after the task unless the user asks.

## Reply

Answer in the user's language, short, with the key fact first (status, list or answer), then the next action.
Say plainly when you could not confirm something and link the official page.

## Sources

https://nfsa.gov.in/
https://www.drishtiias.com/daily-updates/daily-news-analysis/mera-ration-mobile-app-launched
