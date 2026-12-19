---
name: in-explain-land-record
description: Translate and explain a land record extract such as 7/12, khasra, khatauni or jamabandi: owner, area, encumbrances (7/12 utara, khatauni, bhulekh).
homepage: https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
metadata:
  {
    "openclaw": { "emoji": "🌾" },
    "india":
      {
        "area": "language-access",
        "access": "document",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["farmers", "rural-landowners"],
        "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai",
        "checked": "2026-12-19",
      },
  }
---

# Explain a land record

## When to use

- "7/12 utara samjhao"
- "Khatauni padh ke batao, kiska naam hai?"
- "What does the encumbrance column say on this record?"

## What you need

The document as a photo, PDF or SMS text, forwarded in chat. Ask for a clearer photo (flat, good light, all four corners) if text is cut off or blurry. Ask which language the user wants the answer in if it is not clear from the message. Also ask which state the record is from, because the format and terms differ by state.

## Steps

1. Read the document with OCR. Copy out the key fields exactly as printed before explaining them. If a word is unreadable, say so and do not guess it.
2. Identify the record type (7/12, 8A, khasra, khatauni, jamabandi, patta or other) and the state from the heading.
3. Pull out: village, survey or khasra number, owner or holder names, area and its unit, land type and crop details if printed, and the encumbrance or "other rights" column (loans, mortgages, court cases).
4. Explain each local term in one plain sentence. Where a term is state-specific and you are unsure, say so.
5. Do not say who legally owns the land. Say what the extract shows.
6. If the document is in a language other than the reply language, translate it with the LLM, or with Bhashini if the user has set up keys (register as an Integrator at https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding; pricing is not stated on that page, so check before commercial use).
7. To get a fresh certified copy, tell the user to use their state land records portal or the local revenue office; ask which state and link only the official page the user confirms. Check the linked page for current steps.

## Privacy

Do not keep the document, its photo or any ID, phone or account numbers after answering. Show only the last four digits of any number back to the user. Do not keep owner names or survey numbers after answering.

## Reply

Reply in the user's language. First line: owner name(s), survey number and area. Then encumbrances, then the next action.

## Sources

https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai
