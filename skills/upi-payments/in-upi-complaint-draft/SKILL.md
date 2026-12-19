---
name: in-upi-complaint-draft
description: Draft the exact complaint for a failed or wrong UPI payment to the app, bank nodal officer or NPCI (UPI complaint, transaction id, UTR, dispute).
homepage: https://www.npci.org.in/what-we-do/upi/dispute-redressal-mechanism
metadata:
  {
    "openclaw": { "emoji": "✍️" },
    "india":
      {
        "area": "upi-payments",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism",
        "checked": "2026-12-19",
      },
  }
---

# Draft UPI complaint to app/bank

## When to use

- "complaint likh do bank ke liye"
- "Draft a complaint, my UPI payment was debited but not received"
- "UPI paise kat gaye par receiver ko nahi mile, shikayat likho"

## What you need

Transaction ID or UTR, date and time, amount, sender app and bank, the receiver's UPI ID, and what went wrong (debited but failed, wrong person, fraud). Ask for each missing item. A screenshot of the payment is enough to read these from.

## Steps

1. Read the screenshot or message and extract the fields above. Show them to the user to confirm.
2. Pick the first place to complain: the UPI app's help section for the payment, then the bank's grievance channel, then the NPCI dispute page. Say that NPCI's page asks users to start with their bank or app.
3. Write the complaint in the language the user asked for: a one-line subject, then the transaction ID, date, amount, accounts (last four digits only), the problem, and the request (reversal, investigation or refund).
4. Add a line that asks for a complaint reference number and the expected resolution time.
5. Give the user the text to copy. The user submits it in the app, to the bank, or on the NPCI page: https://www.npci.org.in/what-we-do/upi/dispute-redressal-mechanism. Do not submit anything for the user.
6. If the complaint is not resolved, point to the escalation skill in-upi-npci-escalate.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Never ask for or keep a UPI PIN, card PIN, CVV or OTP.
In the draft, show account numbers as the last four digits only.

## Reply

Reply in the user's language, short. Put the key fact first, then the next action.

## Sources

https://www.npci.org.in/what-we-do/upi/dispute-redressal-mechanism
