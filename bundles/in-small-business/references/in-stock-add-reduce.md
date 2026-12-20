---
name: in-stock-add-reduce
description: Track shop stock by chat: add purchases, reduce sales and warn on low stock (stock, inventory, maal, kirana, khatam hone wala).
homepage: https://khatabook.com/ta/about/
metadata:
  {
    "openclaw": { "emoji": "📦" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["kirana owners", "shopkeepers"],
        "evidence": "https://khatabook.com/ta/about/",
        "checked": "2026-12-19",
      },
  }
---

# Track stock by chat

## When to use

- "20 packet Maggi aaye, 5 bik gaye"
- "Kya khatam hone wala hai?"
- "Show my stock of rice and dal."

## What you need

Lines such as "20 Maggi aaye" or "5 bik gaye" with the item name, quantity, and unit. Optionally the low-stock level for each item.
A local stock file for the shop kept in the user's workspace.

## Steps

1. Read each line and decide: purchase (aaye, laya, received) adds, sale (bik gaye, becha, sold) reduces. If the item, quantity or direction is unclear, ask before changing anything.
2. Match the item to an existing name, treating spellings and pack sizes as the same item only when clear (Maggi 70g and Maggi 140g are different items). Create a new item when none matches and say so.
3. Update the quantities in the local stock file. Show the change as "Maggi 70g: 12 + 20 = 32".
4. If a sale would take the stock below zero, do not apply it; tell the user and ask whether the count is wrong.
5. Warn when an item is at or below its low level. If no level is set, ask the user for one for the item.
6. When asked what is running out, list items at or below the level, lowest first, with the last purchase date if known.
7. Offer a daily or weekly stock summary only if the user asks.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

The stock file stays local and holds only item names and counts. Do not keep supplier or customer phone numbers.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Show the change just made and the new count first, then any low-stock warning.

## Sources

https://khatabook.com/ta/about/
