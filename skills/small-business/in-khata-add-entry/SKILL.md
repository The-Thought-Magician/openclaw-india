---
name: in-khata-add-entry
description: Record a credit sale (udhaar) or day sale from a typed or spoken line in a running khata (udhaar likho, khata entry, bikri, hisab).
homepage: https://khatabook.com/ta/about/
metadata:
  {
    "openclaw": { "emoji": "📒" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en", "mr", "gu", "bn"],
        "users": ["kirana owners", "shopkeepers", "vegetable sellers"],
        "evidence": "https://khatabook.com/ta/about/",
        "checked": "2026-12-19",
      },
  }
---

# Record a credit sale (udhaar)

## When to use

- "Ramesh ka 500 udhaar likh do"
- "aaj ki bikri 12,300"
- "Aaj ki bikri 12,300"
- The user sends the document or details for this task in chat.

## What you need

The customer's name, the amount and whether it is udhaar given or payment received.
The date if it is not today. Ask which Ramesh if two names match.

## Steps

1. Parse the line: customer, amount in rupees, and direction (credit given, payment received, or day sale).
2. Look up the customer in the local ledger. If two have the same name, ask which one; if none, ask whether to add a new customer.
3. Repeat the entry back: name, amount, date, and the new balance. Ask for a yes before saving, because a wrong amount is hard to trace.
4. Save to the local ledger only. There is no external API and nothing is sent to anyone.
5. For a day sale, add to the day's total and show it.
6. If the amount is unclear, such as a spoken number you are not sure of, ask again. Never round.

## Privacy

Do not store customer phone numbers or addresses beyond what the task needs.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

First line: saved, with name, amount and the new balance.
Use the user's language. Offer to show the full khata.

## Sources

https://khatabook.com/ta/about/
