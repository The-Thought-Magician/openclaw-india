---
name: in-delhi-trade-licence
description: Explain MCD trade licence and health licence renewal steps on the MCD portal, with the user logged in (trade licence, health licence, dukaan license)
homepage: https://mcdonline.nic.in
metadata:
  {
    "openclaw": { "requires": { "config": ["browser.enabled"] }, "emoji": "🏪" },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["shopkeepers"],
        "evidence": "https://mcdonline.nic.in",
        "checked": "2026-12-19",
      },
  }
---

# MCD trade licence renewal

## When to use

- "dukaan ka trade license renew"
- "How do I renew my MCD trade licence?"
- "Trade licence ki last date kya hai?"

## What you need

The licence number or a copy of the current licence, the shop address, and whether the user wants trade licence or health licence renewal. The user logs in themselves.

## Steps

1. If a licence copy was sent, read the licence number, trade, address and validity date printed on it.
2. Open https://mcdonline.nic.in in the OpenClaw browser. Ask the user to log in themselves; they type the mobile number, password, OTP and captcha.
3. Go to the trade licence section after login. Find the licence by its number, then read the status, the renewal option, the fee and the due date shown. Quote only what the page shows.
4. If the portal is down or times out, say so, do not retry in a loop, and suggest trying again later.
5. If the page layout or menu names differ from this skill, describe what you see, do not guess, and point the user to the official page in Sources.
6. If the user wants to renew, show the details and follow the Approval section. Payment is completed by the user in the gateway.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the shop owner's ID numbers or address beyond this chat.

## Reply

Reply in the user's language, short.
First line: the key fact (status, amount, due date or answer), then the next action.
If something could not be confirmed, say so and link the official page.

## Sources

https://mcdonline.nic.in
