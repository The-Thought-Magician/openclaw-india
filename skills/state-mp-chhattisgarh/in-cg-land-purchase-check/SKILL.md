---
name: in-cg-land-purchase-check
description: Read a Chhattisgarh khasra or B-1 PDF and flag owner, area and risks before buying land (zameen kharidne se pehle, khasra check, B1, land risk).
homepage: https://bhuiyan.cg.nic.in/
metadata:
  {
    "openclaw": { "emoji": "⚠️" },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "document",
        "languages": ["hi"],
        "users": ["buyers"],
        "evidence": "https://informatics.nic.in/files/websites/october-2025/chhattisgarh.php",
        "checked": "2026-12-19",
      },
  }
---

# Land-buying risk check (CG)

## When to use

- "zameen kharidne se pehle ye khasra check karo"
- "Is B1 mein koi problem hai?"
- "Check this Bhuiyan PDF before I buy"

## What you need

The khasra, B-1 or RoR PDF or photo from Bhuiyan. Also ask for the seller's name and the claimed area.

## Steps

1. Read the document: district, tehsil, village, khasra number, owner names and shares, total area, land type and remarks or encumbrance notes.
2. Compare the owner and area with what the seller claims and list any mismatch, joint owners, or non-agricultural or restricted notes.
3. Tell the user to verify the original on https://bhuiyan.cg.nic.in/ and run `in-cg-ec` for the deed history.
4. State that this is a read-through, not legal advice; a lawyer should vet before payment.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or OTPs, in memory or files; show only the last four digits back.
Keep only what the user agrees to for reminders.

## Reply

Reply in the user's language, short: red flags first, then the details, then the checks to do before buying.

## Sources

https://bhuiyan.cg.nic.in/
https://informatics.nic.in/files/websites/october-2025/chhattisgarh.php
