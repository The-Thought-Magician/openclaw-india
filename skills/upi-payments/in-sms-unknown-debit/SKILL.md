---
name: in-sms-unknown-debit
description: Identify the merchant behind a cryptic UPI, NACH or ECS debit narration and what to do next (unknown debit, 499 debit, narration, subscription)
homepage: https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
metadata:
  {
    "openclaw": { "emoji": "❓" },
    "india":
      {
        "area": "upi-payments",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["salaried", "students"],
        "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
        "checked": "2026-12-19",
      },
  }
---

# Unknown debit found

## When to use

- "ye 499 ka debit kiska hai"
- "What is this UPI debit on my statement?"
- "Statement mein ek ajeeb debit hai, kya hai?"

## What you need

The SMS or statement line with narration, date and amount, and nearby lines from the statement if available.

## Steps

1. Read the narration. UPI lines usually carry a payee name or handle and a reference; NACH or ECS lines carry a biller or mandate name.
2. Guess the merchant from the name text, and repeat debits of the same amount. Say it is a guess.
3. Ask the user if they subscribed to anything near that date, for example an app, OTT or insurance.
4. If the user does not recognise it, tell the user to call their bank, using the number on the bank's website or card, to ask for the payee details and to block it. If a mandate exists, use `in-mandate-autopay` to revoke.
5. If it may be fraud, tell the user to report it at https://cybercrime.gov.in and to the bank immediately.

## Privacy

Do not keep full account, card, Aadhaar or PAN numbers, UPI IDs or phone numbers from what the user sends; show only the last four digits back.

## Reply

Reply in the user's language. First line: your best guess of who it is, marked as a guess. Then what to do.

## Sources

https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
https://cybercrime.gov.in
