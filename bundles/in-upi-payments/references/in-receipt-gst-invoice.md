---
name: in-receipt-gst-invoice
description: Match a UPI payment to a supplier invoice for a small trader using the statement (invoice match, GST bill, supplier payment, reconciliation)
homepage: https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
metadata:
  {
    "openclaw": { "emoji": "🧮" },
    "india":
      {
        "area": "upi-payments",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["msme", "shopkeepers"],
        "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
        "checked": "2026-12-19",
      },
  }
---

# Match payment to GST invoice

## When to use

- "is payment ka bill match karo"
- "Match these UPI payments to my supplier invoices"
- "Supplier ko jo diya uska invoice kaunsa hai?"

## What you need

The invoice as PDF or photo and the bank or UPI statement for the period.

## Steps

1. From each invoice read: supplier name, invoice number, date, GSTIN as printed, taxable value, GST and total.
2. From the statement read: date, amount, payee and UTR.
3. Match by amount first, then name and nearby dates. Show a table: invoice, payment, difference.
4. List invoices with no payment, payments with no invoice, and part payments.
5. Do not file or change any GST return. For tax questions, point to the user's accountant or the GST portal.

## Privacy

Do not keep GSTIN, PAN, account numbers or UPI IDs after the task; show only the last four digits back.

## Reply

Reply in the user's language. First line: how many invoices matched out of how many. Then the unmatched ones.

## Sources

https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
