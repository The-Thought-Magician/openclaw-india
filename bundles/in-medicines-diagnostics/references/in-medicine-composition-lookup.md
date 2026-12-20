---
name: in-medicine-composition-lookup
description: Find the generic salt and strength of a brand medicine (Dolo 650 mein kya hai, composition, salt name, Pharma Sahi Daam)
homepage: https://nppaipdms.gov.in/NPPA/PharmaSahiDaam/
metadata:
  {
    "openclaw": { "emoji": "⚗️" },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2242917",
        "checked": "2026-12-19",
      },
  }
---

# Find the salt of a brand

## When to use

- "Dolo 650 mein kya hota hai"
- "What is the salt in this tablet?"
- "Is strip ki composition batao"

## What you need

The brand name and strength, or a photo of the strip or box showing the composition line.

## Steps

1. If the user sends a photo, read the composition line printed on the strip or box first. It is the most reliable source.
2. If only a brand name is given, look it up in the NPPA Pharma Sahi Daam list at https://nppaipdms.gov.in/NPPA/PharmaSahiDaam/. It has no public API, so ask the user to open it and send a screenshot, or use the app.
3. Report the salt, the strength per unit and the form (tablet, syrup, injection). Many brands share a name with different strengths, so confirm the strength.
4. If you cannot confirm the match, say so and ask for a photo of the strip. Do not guess from memory.
5. This is not medical advice. For any decision about taking, stopping or changing a medicine, send the user to their doctor or pharmacist.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep photos after answering.

## Reply

Answer in the user's language, short, with the key fact first, then the next action.
Use plain words and say what you could not confirm.

## Sources

https://nppaipdms.gov.in/NPPA/PharmaSahiDaam/
https://pib.gov.in/PressReleasePage.aspx?PRID=2242917
