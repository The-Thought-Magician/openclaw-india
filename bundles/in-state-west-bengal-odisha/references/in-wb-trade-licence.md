---
name: in-wb-trade-licence
description: Help a West Bengal shopkeeper apply for or renew a municipal trade licence on the urban services portal (trade licence, renewal, dokan).
homepage: https://wburbanservices.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏪", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["bn", "hi", "en"],
        "users": ["shopkeepers"],
        "evidence": "https://wburbanservices.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Trade licence and renewal

## When to use

- "trade licence renew"
- "Meri dukaan ka trade licence kaise renew hoga?"
- "What do I need for a new trade licence in my municipality?"

## What you need

The municipality or corporation, shop address, existing licence number for renewal, and the user's portal login.

## Steps

1. Open https://wburbanservices.gov.in in the OpenClaw browser and ask the user to sign in themselves.
2. Find the trade licence service for the user's municipality: new application or renewal.
3. Read the document list and fee shown for the user's case. Compare with what the user has and list gaps.
4. For renewal, enter the licence number and read the dues shown.
5. If a captcha or OTP appears, stop and ask the user to enter it. If the site is down, times out or looks different from these steps, say so, do not guess, and send the user to the linked official page to check.
6. Fill the form only from details the user gave, then follow the Approval section.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: dues or the documents missing. Then the next step. Reply in the user's language.

## Sources

https://wburbanservices.gov.in
