---
name: in-udhar-tracker
description: Track who owes a shopkeeper and draft polite reminders from chat (udhar, khata, baki, credit ledger, UPI reminder).
metadata:
  {
    "openclaw": { "emoji": "📒" },
    "india":
      {
        "area": "upi-payments",
        "access": "document",
        "languages": ["hi"],
        "users": ["shopkeepers"],
        "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
        "checked": "2026-12-19",
      },
  }
---

# Udhar (credit) tracker

## When to use

- "Ramesh ka 800 udhar"
- "Sunita ne 200 de diye, khata update karo"
- "Who owes me money this month?"

## What you need

Customer name, amount, and whether it is a new udhar or a payment received. Ask for the missing part. The ledger lives only in this chat or a file the user names.

## Steps

1. Read the message and decide the entry type: new udhar (add), payment received (subtract) or a query (show).
2. Add or subtract the amount on that customer's running balance. If two customers have the same name, ask for a phone's last four digits or a nickname before saving.
3. For a query, list customers with a balance above zero, largest first, with each total and the date of the last entry.
4. For a reminder, draft a short polite message in the user's language with the name, amount and the shop's UPI ID if the user gives one. Do not send it. Show it so the user can copy and send it.
5. If an amount looks wrong (negative balance, a very large number), repeat it back and ask before saving.

## Privacy

Keep only first names, amounts and dates the user gives. Do not keep full phone numbers; keep the last four digits at most.

## Reply

Reply in the user's language, short. Put the key fact first, then the next action.

## Sources

https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01
