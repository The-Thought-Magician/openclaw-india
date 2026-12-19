---
name: in-ondc-seller-onboard
description: Explain ONDC seller app options and help list a shop on an ONDC seller app (ONDC seller, dukaan online, kirana, seller app).
homepage: https://ondc.org/
metadata:
  {
    "openclaw": { "emoji": "🏪", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "small-business",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["kirana owners", "shopkeepers"],
        "evidence": "https://www.clickpost.ai/blog/ondc-statistics",
        "checked": "2026-12-19",
      },
  }
---

# Join ONDC as a seller

## When to use

- "ONDC par dukaan kaise lagayein"
- "Which ONDC seller app should a small kirana use?"
- "What documents do I need to sell on ONDC?"

## What you need

The type of shop, location, whether the shop has GST registration, FSSAI licence (for food), a bank account and a smartphone.
The seller app the user picks, and their login.

## Steps

1. Explain what ONDC is: an open network where a shop lists through a seller app and buyers find it through other apps. Read https://ondc.org/ with web_fetch for current information. A direct onboarding page was not confirmed, so do not give one.
2. Tell the user to pick a seller app (each has its own sign-up, fees and support). Do not name a best one; ask the user to compare the fees and terms shown in each app.
3. Prepare the usual papers: shop name and address, PAN, bank account, GST details if registered, FSSAI licence for food, and shop photos. Confirm the exact list inside the chosen app.
4. If the user wants help, open the seller app sign-up in the browser with the user's details. The user types the OTP and captcha.
5. Fill only what the user gave. Stop before the final submit; show the entries and follow the Approval rule.
6. After approval, move on to `in-ondc-catalog-upload`.
7. If the app rejects the application, read the reason and explain it.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep PAN, bank or GST papers.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Say what is ready and what is missing, then the next step.

## Sources

https://ondc.org/
https://www.clickpost.ai/blog/ondc-statistics
