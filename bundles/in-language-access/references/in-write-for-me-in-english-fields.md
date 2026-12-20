---
name: in-write-for-me-in-english-fields
description: Turn your name, address and job into English entries for English-only forms (mera address English mein likho, transliteration, translate, form fill help).
homepage: https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
metadata:
  {
    "openclaw": { "emoji": "🔤" },
    "india":
      {
        "area": "language-access",
        "access": "document",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["farmers", "migrants", "workers"],
        "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai",
        "checked": "2026-12-19",
      },
  }
---

# English entries for an English-only form

## When to use

- "mera address English mein likho"
- "Is form mein naam aur pata English mein kaise bharun"
- "Meri kheti ka kaam English form mein kya likhun"
- The user sends a photo of a form or ID and asks for the English spelling.

## What you need

The details in the user's own language or script: name, father's or spouse's name, address, occupation.
A photo of an ID or the form helps; ask which field is being filled and any character limit.
If the form is open on a screen, ask the user to read out or paste the field labels.

## Steps

1. Ask for each field one at a time, or read them from the document sent.
2. Transliterate names and places: write the sounds in English letters, do not translate them.
   If an ID card already shows the English spelling, copy that spelling exactly so the form matches the ID.
3. Translate only descriptive fields such as occupation (for example "kisan" as "Farmer").
4. Give each entry in a list with its field label.
   For addresses, split into house or village, post office, district, state and PIN as the form asks; ask for the PIN if missing.
5. Show the entries and ask the user to confirm the spelling, because a spelling mismatch can cause a rejection.
6. For long or frequent use, the Bhashini transliteration and translation APIs exist; they need self-serve registration as an Integrator with email verification (see the Bhashini page below).
   Pricing and commercial terms are not on that page, so check before commercial use.
   An LLM can do the language step without them.
7. You do not open or fill the form; the user types the entries.

## Privacy

Do not keep names, addresses or ID numbers after the chat.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language.
List each field and its English entry on its own line, ready to copy.
End with "Please check the spelling against your ID".

## Sources

https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai
