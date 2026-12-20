---
name: in-receipt-explain
description: Read a forwarded UPI screenshot or SMS and say who paid whom, how much, status, UTR and what to do (payment screenshot, UTR, paisa gaya)
homepage: https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
metadata:
  {
    "openclaw": { "emoji": "🧾" },
    "india":
      {
        "area": "upi-payments",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["elders", "everyone"],
        "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
        "checked": "2026-12-19",
      },
  }
---

# Explain a UPI receipt

## When to use

- "ye payment screenshot dekho, paisa gaya ya nahi?"
- "What does this UPI receipt say?"
- "Is SMS ka matlab batao, kisko paisa gaya?"

## What you need

A screenshot, photo or SMS text of the UPI payment.

## Steps

1. Read: payer, payee, amount, date and time, status (success, failed, pending), UTR or transaction ID, and the bank last four digits.
2. State plainly whether money went out and to whom.
3. If the status is pending or failed, say what that means and use `in-pending-txn` for more.
4. If the user says the receiver did not get it, point to `in-merchant-not-credited`.
5. If any field cannot be read, say which and ask for a clearer image.
6. A screenshot alone is not proof of payment; the bank SMS or statement is.

## Privacy

Do not keep full account, card, Aadhaar or PAN numbers, UPI IDs or phone numbers from what the user sends; show only the last four digits back.

## Reply

Reply in the user's language, short. First line: paid or not, amount and to whom. Then UTR and what to do next.

## Sources

https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
