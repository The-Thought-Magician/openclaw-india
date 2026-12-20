---
name: in-chargeback-card
description: Dispute a wrong card or UPI-linked credit card charge and draft the chargeback request to the card issuer (chargeback, galat charge, card dispute)
homepage: https://cms.rbi.org.in
metadata:
  {
    "openclaw": {
      "emoji": "↩️"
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

# Dispute a card charge

## When to use

- "Card pe galat charge hai"
- "Mere credit card statement mein ek transaction mera nahi hai"
- "How do I dispute a charge on my credit card?"

## What you need

The statement or SMS showing the charge: date, merchant name, amount.
Also ask what went wrong: not mine, charged twice, goods not received, refund not given.

## Steps

1. Read the statement line: date, merchant, amount, last four digits of the card.
2. Sort the reason: unauthorised (not made by the user), duplicate, service not delivered, or refund missing. If unauthorised, tell the user to block the card first via the issuer and see `in-block-upi-card`.
3. Explain that a chargeback is a request through the card issuer under the card network's rules, and that the window and documents needed differ by issuer and network. No verified window was found for this skill, so tell the user to read the time limit in the issuer's card terms or on its dispute page.
4. Tell the user to raise the dispute with the issuer promptly, through the app, netbanking or customer care from the issuer's official site, and to keep the dispute reference.
5. Draft the dispute text: card last four, date, merchant, amount, reason, proof available such as order mail or refund promise. Leave blank any missing fact.
6. If the issuer does not resolve it, the RBI complaint route is https://cms.rbi.org.in; read the page for current conditions.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep full card numbers or statements after the draft is done.

## Reply

Reply in the user's language, short.
First line: the charge and the reason category. Then the next step and the draft dispute.

## Sources

https://www.rbi.org.in/
https://cms.rbi.org.in
