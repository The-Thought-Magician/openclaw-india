---
name: in-ondc-order-handling
description: Explain how to read ONDC order alerts, accept or reject, and mark packed or dispatched in your seller app (ONDC order, naya order).
homepage: https://ondc.org/
metadata:
  {
    "openclaw": { "emoji": "📨" },
    "india":
      {
        "area": "small-business",
        "access": "guide",
        "languages": ["hi", "en"],
        "users": ["kirana owners", "shopkeepers"],
        "evidence": "https://www.clickpost.ai/blog/ondc-statistics",
        "checked": "2026-12-19",
      },
  }
---

# Handle ONDC orders

## When to use

- "Naya ONDC order aaya hai"
- "How do I mark an ONDC order as packed?"
- The user sends a screenshot of an order alert.

## What you need

The seller app name, and a screenshot or text of the order alert if the user has one.

## Steps

1. Read any alert or screenshot: order ID, items, quantity, price, payment mode, and time left to accept.
2. Explain the flow in simple steps: accept or reject the order in the seller app, pack the items, mark it packed, hand it to the delivery partner, and mark it dispatched. The exact buttons differ in each seller app; ask the user which app and describe the steps they will see.
3. Order handling over the network needs a registered ONDC network participant, so this skill cannot act for the user. The user performs each action in the seller app on their phone.
4. Help the user decide: check stock for each item before accepting, and reject at once if an item is out of stock.
5. Say that accepting late or cancelling can have a penalty in some apps; tell the user to check the app's terms.
6. If a screenshot shows an error or a stuck order, explain it and say to contact the seller app's support.

## Privacy

Do not keep buyer names, addresses or phone numbers from alerts.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Give the order summary first (items, amount, time left), then the next step for the user to do in the app.

## Sources

https://ondc.org/
https://www.clickpost.ai/blog/ondc-statistics
