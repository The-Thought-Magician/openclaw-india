---
name: in-price-compare
description: Compare the price of the same salt across brands and generics from bills and NPPA lookups (sabse sasta brand, MRP compare, price per tablet)
homepage: https://nppaipdms.gov.in/NPPA/PharmaSahiDaam/
metadata:
  {
    "openclaw": { "emoji": "⚖️" },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "guide",
        "languages": ["hi", "en"],
        "users": ["everyone", "shopkeepers"],
        "evidence": "https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-08/The%20Virtual%20Pillbox_Trends%20Shaping%20E-Pharmacy%20Today.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Compare medicine prices

## When to use

- "Telmisartan 40 ka sabse sasta kaun sa brand"
- "Which brand of metformin 500 is cheapest?"
- "Ek hi salt ke brands ke daam compare karo"

## What you need

The salt and strength, and brand prices from bills, strips or screenshots. The pack size matters.

## Steps

1. Tell the user online pharmacies have no public API, so you compare only what the user sends and the NPPA lookup.
2. Ask the user to open the NPPA Pharma Sahi Daam lookup at https://nppaipdms.gov.in/NPPA/PharmaSahiDaam/ and send MRPs for the salt and strength, or send bills.
3. Convert every price to price per tablet or per ml using the pack size. Show them in a table, cheapest first.
4. Make sure all rows are the same salt, strength and form. Drop any that are not.
5. Add that a lower price is not a quality ranking and to ask the doctor or pharmacist before switching. This is not medical advice. For any decision about taking, stopping or changing a medicine, send the user to their doctor or pharmacist.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep bills or screenshots after answering.

## Reply

Answer in the user's language, short, with the key fact first, then the next action.
Use plain words and say what you could not confirm.

## Sources

https://nppaipdms.gov.in/NPPA/PharmaSahiDaam/
