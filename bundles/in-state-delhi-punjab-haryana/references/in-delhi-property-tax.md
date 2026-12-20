---
name: in-delhi-property-tax
description: Explain MCD property tax due, rebate and payment route, with the user logged in to the MCD portal (property tax, MCD, self-assessment, house tax)
homepage: https://mcdonline.nic.in
metadata:
  {
    "openclaw": { "requires": { "config": ["browser.enabled"] }, "emoji": "🏠" },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["homeowners", "shopkeepers"],
        "evidence": "https://mcdonline.nic.in",
        "checked": "2026-12-19",
      },
  }
---

# MCD property tax due and payment

## When to use

- "property tax kab tak bharna hai"
- "How much property tax do I owe MCD this year?"
- "MCD house tax ka rebate kab tak milega?"

## What you need

The property ID or the MCD property tax bill or receipt (photo or PDF). The user logs in to the MCD portal themselves. If neither is available, ask for the property ID.

## Steps

1. If the user sent a bill or receipt, read the property ID, assessment year, amount due and any due date printed on it.
2. Open https://mcdonline.nic.in in the OpenClaw browser. Ask the user to log in themselves; they type the mobile number, password, OTP and captcha.
3. Go to the property tax section after login. Find the property by its ID, then read the amount due, the last payment and any rebate or last date shown on the page. Do not state dates or rebate rates from memory; quote only what the page or bill shows.
4. If the portal is down or times out, say so, do not retry in a loop, and suggest trying again later.
5. If the page layout or menu names differ from this skill, describe what you see, do not guess, and point the user to the official page in Sources.
6. If the user wants to pay or file a self-assessment, show the figures first and follow the Approval section. Payment is completed by the user in the gateway.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the owner name or address beyond this chat.

## Reply

Reply in the user's language, short.
First line: the key fact (status, amount, due date or answer), then the next action.
If something could not be confirmed, say so and link the official page.

## Sources

https://mcdonline.nic.in
