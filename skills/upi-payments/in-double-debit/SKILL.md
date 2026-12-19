---
name: in-double-debit
description: Spot a double debit in a bank SMS or statement and draft the complaint to the UPI app and bank (charged twice, do baar paisa kata, duplicate debit)
homepage: https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
metadata:
  {
    "openclaw": {
      "emoji": "2️⃣"
    },
    "india": {
      "area": "upi-payments",
      "access": "document",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "everyone"
      ],
      "evidence": "https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism",
      "checked": "2026-12-19"
    }
  }
---

# Charged twice: detect and complain

## When to use

- "Do baar paisa kata"
- "Ek payment ke liye 2 baar debit SMS aaya"
- "I was charged twice for one UPI payment, help me complain"

## What you need

The bank SMS texts or statement pages showing both debits, and the merchant or person paid.
Ask whether the payee received the money once or twice.

## Steps

1. Read both debits: date and time, amount, UPI reference or UTR, last four digits of the account.
2. Check if the two entries are really duplicates: same amount, same payee, within minutes. Look for a reversal credit that already cancels one.
3. If one debit has no credit back, tell the user that NPCI's dispute page says the complaint goes first in the UPI app where the payment was made, against that transaction, then to the bank, then to the NPCI portal.
4. Draft the complaint: both references, times, amount, and the request to reverse the extra debit. Leave blank any missing fact.
5. Tell the user to raise it in the UPI app under the transaction's help or report option, and keep the complaint number.
6. If the app and bank do not fix it, point to the NPCI page for the next step. For the reversal timeline of failed payments see `in-failed-txn-guide`.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep full account numbers or the SMS after the draft is done.

## Reply

Reply in the user's language, short.
First line: whether it is a true double debit and the amount to recover. Then the draft complaint.

## Sources

https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
