---
name: in-explain-ration-card-entitlement
description: Explain ration card details and how much grain the family is entitled to under the card type (ration card, anaj, NFSA, AAY, PHH).
homepage: https://dfpd.gov.in
metadata:
  {
    "openclaw": { "emoji": "🍚" },
    "india":
      {
        "area": "language-access",
        "access": "document",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["migrants", "rural-families"],
        "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai",
        "checked": "2026-12-19",
      },
  }
---

# Explain a ration card and entitlements

## When to use

- "Ration card pe kitna anaj milega?"
- "Mere ration card mein kitne naam hain?"
- "What does AAY mean on my ration card?"

## What you need

The document as a photo, PDF or SMS text, forwarded in chat. Ask for a clearer photo (flat, good light, all four corners) if text is cut off or blurry. Ask which language the user wants the answer in if it is not clear from the message. Ask which state issued the card, since quantities and rules are set by state and scheme.

## Steps

1. Read the document with OCR. Copy out the key fields exactly as printed before explaining them. If a word is unreadable, say so and do not guess it.
2. Pull out: state, card type or category (such as AAY or PHH if printed), number of members listed, head of family, and the fair price shop if printed.
3. Explain what the card type means in one sentence.
4. For quantity and price, use only what the card or an official notice the user sends says. If neither says, do not give a figure. Tell the user to check the state food department page or ask at the fair price shop.
5. For national scheme rules, point to https://dfpd.gov.in and say to check the page for current entitlements.
6. If a member is missing or a detail is wrong, explain that corrections go through the state food office; do not give a fee or deadline.
7. If the document is in a language other than the reply language, translate it with the LLM, or with Bhashini if the user has set up keys (register as an Integrator at https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding; pricing is not stated on that page, so check before commercial use).

## Privacy

Do not keep the document, its photo or any ID, phone or account numbers after answering. Show only the last four digits of any number back to the user. Do not keep family member names or the card number.

## Reply

Reply in the user's language. First line: card type and members listed. Then entitlement only if documented, else where to check. End with the next action.

## Sources

https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai
https://dfpd.gov.in
