---
name: in-credit-card-due
description: Read a credit card statement SMS or email and give total due, minimum due and due date, and the cost of paying only the minimum (card due, bill date)
homepage: https://www.rbi.org.in/
metadata:
  {
    "openclaw": {
      "emoji": "🗓️"
    },
    "india": {
      "area": "upi-payments",
      "access": "document",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "salaried"
      ],
      "evidence": "https://www.rbi.org.in/",
      "checked": "2026-12-19"
    }
  }
---

# Credit card due date and minimum

## When to use

- "Credit card kab bharna hai?"
- "Is statement mein minimum due kitna hai?"
- "When is my card payment due and how much?"

## What you need

The statement email, PDF, or the statement SMS text.
If the statement is a PDF with a password, ask the user for it for this one use.

## Steps

1. Read the statement: card issuer, last four digits, statement date, total amount due, minimum amount due, payment due date and any finance charge or late fee lines.
2. Give total due, minimum due and due date. Use the figures printed on the statement only.
3. Explain in plain words: paying the total due avoids interest on new spends in most cards; paying only the minimum keeps the account current but interest is charged on the unpaid part. Say that the rate is printed on the statement or in the issuer's terms and is not guessed here.
4. If the user gives the interest rate from the statement, compute the approximate cost for one month on the unpaid balance, and label it an estimate.
5. Offer a reminder two days before the due date. Create it only after the user says yes.
6. If the due date has passed, say so and tell the user to check the issuer's app for the latest balance. For payment, offer `in-card-bill-pay-bbps`.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the card number or statement after the reply. Keep only the due date and amount if the user wants a reminder.

## Reply

Reply in the user's language, short.
First line: total due, minimum due, due date. Then the interest note and the reminder offer.

## Sources

https://www.rbi.org.in/
