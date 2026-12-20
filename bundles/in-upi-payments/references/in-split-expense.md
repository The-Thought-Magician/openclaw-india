---
name: in-split-expense
description: Work out who owes whom after a trip or flat bills and write UPI request text (hisaab, split bill, trip expense, flatmates)
homepage: https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
metadata:
  {
    "openclaw": { "emoji": "🤝" },
    "india":
      {
        "area": "upi-payments",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["flatmates", "students"],
        "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
        "checked": "2026-12-19",
      },
  }
---

# Split expenses with friends

## When to use

- "trip ka hisaab"
- "Split this bill between four of us"
- "Flat ke bills mein kisko kitna dena hai?"

## What you need

Each expense: who paid, how much, and who shared it.
Names of the people and any unequal shares.

## Steps

1. List each expense and the people sharing it. Ask if shares are equal; if not, get each share.
2. Compute each person's net: paid minus own share.
3. Reduce to the fewest payments from those who owe to those owed.
4. Show a table: payer, receiver, amount.
5. If the user wants a request, write plain text such as "Please pay Rs X to <name>" for the user to send. Only build a upi://pay link if the user gives the receiver's UPI ID, and the user taps it themselves.
6. Never enter a UPI PIN or approve a payment.

## Privacy

Keep only names and amounts for the task. Do not store UPI IDs or phone numbers afterwards.

## Reply

Reply in the user's language. First line: who pays whom how much. Then request text.

## Sources

https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
