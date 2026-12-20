---
name: in-mrp-vs-bill-audit
description: Check a pharmacy or hospital medicine bill photo for prices above ceiling or MRP, expired batches and wrong GST (bill check, overcharge, MRP, ceiling price)
homepage: https://nppaipdms.gov.in/NPPA/PharmaSahiDaam/
metadata:
  {
    "openclaw": { "emoji": "🧮" },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["caregivers", "elders"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2242917",
        "checked": "2026-12-19",
      },
  }
---

# Audit my pharmacy bill

## When to use

- "Ye bill check karo, sahi hai?"
- "Is my hospital pharmacy bill overcharged?"
- "Bill mein MRP se zyada toh nahi liya?"

## What you need

A clear photo or PDF of the bill, and photos of the strips if the user wants the MRP checked.

## Steps

1. Read each line: medicine, batch, expiry, quantity, MRP, rate charged, GST and total. Flag lines you cannot read.
2. Flag any expiry date before the bill date or too close to use. Flag a charge above the printed MRP.
3. For ceiling price and MRP, use the NPPA Pharma Sahi Daam lookup at https://nppaipdms.gov.in/NPPA/PharmaSahiDaam/. It has no public API, so ask the user to open it and send the result for each flagged medicine.
4. Check that GST and the total add up. Do not say a GST rate is right or wrong without the user's linked official rate; say to check it.
5. List every flagged line with the reason. If there is an overcharge, offer the in-overcharge-complaint skill. Say a flag is a question for the chemist, not proof.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the bill photo, patient name or card numbers after answering.

## Reply

Answer in the user's language, short, with the key fact first, then the next action.
Use plain words and say what you could not confirm.

## Sources

https://nppaipdms.gov.in/NPPA/PharmaSahiDaam/
https://pib.gov.in/PressReleasePage.aspx?PRID=2242917
