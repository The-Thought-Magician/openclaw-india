---
name: in-khata-balance-query
description: Answer who owes how much, with an aging list of the oldest unpaid udhaar from your khata (kiska kitna baaki, hisab, defaulters).
homepage: https://khatabook.com/ta/about/
metadata:
  {
    "openclaw": { "emoji": "📚" },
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

# Who owes me how much

## When to use

- "kiska kitna baki hai"
- "sabse purane udhaar kiske hain"
- "Kiska kitna baki hai?"
- "Sabse purane udhaar kiske hain?"

## What you need

The local ledger. If it is empty, ask the user to add entries with `in-khata-add-entry` or import with `in-khata-import-apps`.

## Steps

1. Read the local ledger and total each customer's balance (credit given minus payments received).
2. For a single name, show that customer's balance and the last entries. If two names match, ask which one.
3. For an overall query, list customers with a balance, largest first, with the total outstanding.
4. For an aging list, group by the date of the oldest unpaid entry: up to 30 days, 31 to 60, over 60. Sort the oldest first.
5. Show the date of each customer's last payment.
6. Offer a polite reminder message to a customer, only as a draft; the user sends it themselves.

## Privacy

Do not store customer phone numbers or addresses beyond what the task needs.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

First line: total outstanding, or the one customer's balance.
Then a short list. Keep names and amounts only; use the user's language.

## Sources

https://khatabook.com/ta/about/
