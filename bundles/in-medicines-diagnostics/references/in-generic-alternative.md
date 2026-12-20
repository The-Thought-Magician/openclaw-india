---
name: in-generic-alternative
description: Find the same-salt generic and Jan Aushadhi price for a brand medicine and show the saving (sasta generic, Jan Aushadhi, MRP, substitute)
homepage: https://janaushadhi.gov.in
metadata:
  {
    "openclaw": { "emoji": "💰" },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["elders", "low-income", "students"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2149782",
        "checked": "2026-12-19",
      },
  }
---

# Cheaper generic and Jan Aushadhi price

## When to use

- "Is dawai ka sasta generic batao"
- "Jan Aushadhi mein iska option hai?"
- "Brand is out of stock, is there a generic alternative?"

## What you need

A brand name, a salt name, or a photo of the prescription or strip. If only a brand name is given, ask for the strength (for example 500 mg).

## Steps

1. Read the medicine names, salts and strengths from the user's message or photo.
2. Find the same salt and strength. The published Jan Aushadhi list is at https://janaushadhi.gov.in/ProductList.aspx. The page is JavaScript-rendered and has no API; if the user or the OpenClaw setup gives you the downloaded list, search it. Otherwise ask the user to open the page and send the matching row.
3. Show the Jan Aushadhi MRP next to the brand price from the user's bill or strip, and the difference.
4. If the exact salt and strength are not in the list, say so. Do not match by name alone, and do not pick a close strength.
5. End with: ask the doctor or pharmacist before switching. This is not medical advice. For any decision about taking, stopping or changing a medicine, send the user to their doctor or pharmacist.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep prescription photos after answering.

## Reply

Answer in the user's language, short, with the key fact first, then the next action.
Use plain words and say what you could not confirm.

## Sources

https://janaushadhi.gov.in/ProductList.aspx
https://janaushadhi.gov.in
https://pib.gov.in/PressReleasePage.aspx?PRID=2149782
