---
name: in-nlem-check
description: Check if a medicine is in the National List of Essential Medicines (NLEM 2022) and under price control (NLEM check, essential medicine, DPCO)
homepage: https://nppaipdms.gov.in
metadata:
  {
    "openclaw": { "emoji": "📋" },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://nppaipdms.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Essential medicine check

## When to use

- "Ye NLEM mein hai?"
- "Is this medicine under price control?"
- "Is dawai ka daam control mein hai?"

## What you need

The medicine name and strength, or the NLEM PDF if the user has it.

## Steps

1. Get the salt name and strength. If only a brand is given, find the salt on the strip or ask the user to send a photo.
2. The NLEM 2022 list is published by the health ministry and NPPA as a PDF with no API. Check the NPPA site https://nppaipdms.gov.in for the current list. If the user sends the PDF, search it for the salt and strength.
3. Report whether the salt, strength and form are listed. Say that being in the NLEM means the price is capped by NPPA, and that other medicines may still be controlled by other rules.
4. If you cannot confirm, say so and give the NPPA link. Do not answer from memory. This is not medical advice. For any decision about taking, stopping or changing a medicine, send the user to their doctor or pharmacist.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep photos after answering.

## Reply

Answer in the user's language, short, with the key fact first, then the next action.
Use plain words and say what you could not confirm.

## Sources

https://nppaipdms.gov.in
