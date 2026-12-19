---
name: in-emi-tracker
description: Track loan EMI dates and amounts from bank SMS and warn before a bounce when the account balance is low (EMI, loan, ECS bounce, auto-debit)
homepage: https://www.rbi.org.in/
metadata:
  {
    "openclaw": {
      "emoji": "📆"
    },
    "india": {
      "area": "upi-payments",
      "access": "document",
      "languages": [
        "hi"
      ],
      "users": [
        "salaried"
      ],
      "evidence": "https://www.rbi.org.in/",
      "checked": "2026-12-19"
    }
  }
---

# Loan EMI tracker

## When to use

- "EMI bounce na ho, dates yaad dilao"
- "Mere sab loan EMI kab kat-te hain?"
- "Track my EMI dates from these SMS messages"

## What you need

Bank or lender SMS messages about EMI debits or reminders, pasted or forwarded as screenshots.
Ask for the current balance only if the user wants a bounce warning.

## Steps

1. Read each SMS: lender name, loan type if stated, EMI amount, debit date, last four digits of the account, and any bounce or penalty line.
2. Build one list sorted by date: lender, amount, next debit date. Say which are confirmed from an SMS and which are assumed to repeat monthly.
3. Add up EMIs due in the next seven days. If the user gave a balance and it is lower than that sum, warn clearly and give the shortfall.
4. If a bounce SMS is present, say so first, tell the user to pay the EMI through the lender's app or branch and to read the lender's terms for the bounce charge. Do not state a charge amount.
5. Offer reminders two days before each debit. Create them only after the user says yes.
6. Do not give advice on restructuring or credit scores; for hardship, tell the user to talk to the lender. The RBI site has the official complaint route.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Keep only lender name, amount and date for reminders, and only if the user agrees. Delete the SMS text.

## Reply

Reply in the user's language, short.
First line: next EMI, amount and date, or a bounce warning. Then the list.

## Sources

https://www.rbi.org.in/
