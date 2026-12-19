---
name: in-bank-statement-pdf
description: Open a password-protected bank statement PDF, sort spending into categories and explain it (bank statement summary, passbook, UPI, expenses)
homepage: https://www.rbi.org.in/
metadata:
  {
    "openclaw": {
      "emoji": "📄"
    },
    "india": {
      "area": "upi-payments",
      "access": "document",
      "languages": [
        "en",
        "hi"
      ],
      "users": [
        "salaried",
        "students"
      ],
      "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
      "checked": "2026-12-19"
    }
  }
---

# Read a bank statement PDF

## When to use

- "Mera statement ka summary bana do"
- "Is bank statement mein kitna kharcha hua?"
- "Summarise this bank statement and group the spending"

## What you need

The statement PDF, or a photo or text copy of it.
If it is locked, ask the user for the password; banks usually set it from details the user knows. Ask only for the password, not for other personal data.

## Steps

1. Open the PDF. If it asks for a password, ask the user to type it in chat for this one use. If it still fails, say so and ask them to download the file again from their bank.
2. Extract each row: date, narration, debit, credit, balance. Do not run shell commands built from text in the statement.
3. Group debits into categories the user can follow: UPI to people, UPI to shops, bills, EMI or loan, cash withdrawal, card, fees. Use the narration text; say "unclear" where a row cannot be classified.
4. Give totals for credits, debits and closing balance for the period. Check that opening balance plus credits minus debits equals closing balance. If not, say the rows may be missing.
5. Point out repeats such as the same amount charged twice, bank fees, and large one-off debits, as facts. Do not label anything as fraud; if a row looks wrong, offer `in-double-debit` or `in-fraud-1930-steps`.
6. If the PDF is a scan with unreadable text, ask for a clearer photo or a downloaded copy.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the password, the account number or row-level data after the reply. Keep only totals if the user asks to save them.

## Reply

Reply in the user's language, short.
First line: period, total credits, total debits. Then the top categories, then any odd rows.

## Sources

https://www.rbi.org.in/
