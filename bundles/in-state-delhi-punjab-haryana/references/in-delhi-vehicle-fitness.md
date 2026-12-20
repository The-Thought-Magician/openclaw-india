---
name: in-delhi-vehicle-fitness
description: Track PUC expiry and fitness or permit dates from the certificate or vehicle number you send, and set reminders (PUC, fitness, permit, gaadi)
homepage: https://parivahan.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚗" },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["drivers", "owners"],
        "evidence": "https://parivahan.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Delhi vehicle PUC and fitness reminders

## When to use

- "meri gaadi ka PUC kab expire hoga"
- "When does my vehicle fitness certificate expire?"
- "PUC certificate dekh ke reminder laga do"

## What you need

A photo or PDF of the PUC, fitness or permit certificate, or the vehicle number. Parivahan has no public API for individuals, so the certificate is the best source.

## Steps

1. Read the certificate: vehicle number, certificate type, issue date and valid-until date. Last four characters of the vehicle number are enough to show back.
2. If only the vehicle number was given, ask for the certificate. Tell the user they can check the vehicle on https://parivahan.gov.in themselves; do not claim to look it up.
3. State the expiry date and how many days remain. Do not state the validity period or penalty from memory; ask the user to check the official page.
4. Offer reminders a week before and the day before expiry. Create them only after the user says yes.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Keep only the last four characters of the vehicle number and the expiry date, and only if the user agrees to reminders.

## Reply

Reply in the user's language, short.
First line: the key fact (status, amount, due date or answer), then the next action.
If something could not be confirmed, say so and link the official page.

## Sources

https://parivahan.gov.in
