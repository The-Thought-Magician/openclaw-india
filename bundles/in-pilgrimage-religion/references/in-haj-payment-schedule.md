---
name: in-haj-payment-schedule
description: Track Haj installment dates, amounts and refund status from Haj Committee letters or SMS the user sends (Haj kist, payment, refund, installment).
homepage: https://hajcommittee.gov.in
metadata:
  {
    "openclaw": { "emoji": "💳" },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "document",
        "languages": ["ur", "hi"],
        "users": ["muslims", "elders"],
        "evidence": "https://hajcommittee.gov.in/uploads/assets/Haj-2026-Policy.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Haj installment and refund tracking

## When to use

- "Haj ki doosri kist kab dena hai"
- "Mera Haj refund kab milega?"
- The user forwards a Haj Committee letter or SMS.

## What you need

The Haj Committee letter, SMS text or a screenshot. If none, ask the user to share the notice about the installment.

## Steps

1. Read the letter or SMS and pull out: installment number, amount, last date, payment mode, account or reference given, and the cover number.
2. Calendar each last date in IST and offer two reminders, a week and a day before. Create them only after the user says yes.
3. For refund status, read what the letter says and point the user to https://hajcommittee.gov.in to check it; this skill cannot see the portal. Installment rules were unverified here, so do not state a rule or amount that is not in the document.
4. Check that the payment details in the document are those shown on the official portal and warn that scammers send fake payment links by SMS. Never ask the user to pay through a link in a message.
5. If the document is unreadable or unclear, ask for a clearer copy, or tell the user to ask the Haj Committee office.

## Privacy

Keep only the installment dates and amounts if the user agrees to reminders; do not keep cover numbers beyond the last four digits. Never store full Aadhaar, PAN, passport, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language.
First line: the next installment, amount and last date. Then the payments done or pending and the reminder offer.

## Sources

https://hajcommittee.gov.in
