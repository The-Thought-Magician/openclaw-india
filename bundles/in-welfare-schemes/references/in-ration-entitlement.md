---
name: in-ration-entitlement
description: Find out how much rice and wheat a family gets this month and at what price, and what AAY and PHH cards mean (ration entitlement, Mera Ration).
homepage: https://nfsa.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🍚", "requires": { "config": ["browser.enabled"] } },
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

# Monthly ration entitlement

## When to use

- "is mahine kitna rashan milega"
- "AAY aur PHH card me kya fark hai"
- "How much grain does my family get under the ration card?"

## What you need

The user's state and ration card number, and the user's own login to the Mera Ration app or state portal (Aadhaar OTP, typed by the user).
There is no public API.

## Steps

1. Open the state food portal via https://nfsa.gov.in/, or ask the user to open the Mera Ration app and read the entitlement screen.
2. If using the browser, the user types the OTP; then open the page showing the card type, members and monthly quota.
3. Read the card type (AAY or PHH), the grain per person or per card, and the price per kg shown.
4. Explain AAY and PHH briefly in plain words using the NFSA site; quotas and prices differ by state, so quote only what the page shows.
5. The official FAQ for the app is at https://nfsa.gov.in/doc/FAQ_for_Mera_Ration_2.pdf.
6. If the page shows nothing for this month, say so and send the user to the fair price shop or the supply office.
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
https://nfsa.gov.in/doc/FAQ_for_Mera_Ration_2.pdf
https://www.drishtiias.com/daily-updates/daily-news-analysis/mera-ration-mobile-app-launched
