---
name: in-sms-explain
description: Decode a bank debit, credit, mandate or low-balance SMS into plain words (bank SMS, debit alert, credit alert, a/c, UPI ref)
homepage: https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
metadata:
  {
    "openclaw": { "emoji": "💬" },
    "india":
      {
        "area": "upi-payments",
        "access": "document",
        "languages": ["hi"],
        "users": ["everyone"],
        "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
        "checked": "2026-12-19",
      },
  }
---

# Explain this bank SMS

## When to use

- "ye debit SMS kya hai"
- "What does this bank SMS mean?"
- "Mere account se paisa kyun kata, SMS dekho"

## What you need

The SMS text or a screenshot.

## Steps

1. Read: bank name, last four digits of account, debit or credit, amount, date, balance if shown, and the reference (UPI ref, NACH, IMPS, ATM).
2. Say in one sentence what happened and who got the money, if the SMS says.
3. If it is a mandate or AutoPay alert, use `in-mandate-autopay`; if the debit is unknown, use `in-sms-unknown-debit`.
4. If the SMS asks the user to click a link or share an OTP, treat it as a scam and use `in-scam-check-message`.
5. If unclear, say what is missing.

## Privacy

Do not keep full account, card, Aadhaar or PAN numbers, UPI IDs or phone numbers from what the user sends; show only the last four digits back.

## Reply

Reply in the user's language, short. First line: money out or in, amount, to or from whom. Then anything that needs action.

## Sources

https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
