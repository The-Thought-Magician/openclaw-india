---
name: in-explain-school-circular
description: Translate and summarise a school or college circular or fee notice for parents: dates, fees, what to send (school circular, fee notice, PTM).
homepage: https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
metadata:
  {
    "openclaw": { "emoji": "🏫" },
    "india":
      {
        "area": "language-access",
        "access": "document",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["parents"],
        "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai",
        "checked": "2026-12-19",
      },
  }
---

# Translate a school circular

## When to use

- "School ka circular Hindi mein batao"
- "Is notice mein fees ki last date kya hai?"
- "Summarise this circular in Marathi."

## What you need

The document as a photo, PDF or SMS text, forwarded in chat. Ask for a clearer photo (flat, good light, all four corners) if text is cut off or blurry. Ask which language the user wants the answer in if it is not clear from the message. Ask the child's class only if the circular applies to several classes.

## Steps

1. Read the document with OCR. Copy out the key fields exactly as printed before explaining them. If a word is unreadable, say so and do not guess it.
2. Pull out and list: date of the circular, who it is for (class or section), dates and times (holiday, exam, PTM, event), fee amount and last date, items to send or sign, and the contact named on it.
3. Put anything with a date or deadline at the top.
4. Translate the body into the user's language in short lines; keep names, amounts and dates exactly as printed.
5. If the circular asks the parent to pay or sign, say so; do not pay or sign for them. For fee queries, tell them to ask the school office.
6. If the document is in a language other than the reply language, translate it with the LLM, or with Bhashini if the user has set up keys (register as an Integrator at https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding; pricing is not stated on that page, so check before commercial use).
7. Offer a reminder for each date after the user says yes.

## Privacy

Do not keep the document, its photo or any ID, phone or account numbers after answering. Show only the last four digits of any number back to the user. Keep only dates and reminders the user agrees to; drop the child's name.

## Reply

Reply in the user's language. First line: the most urgent date or fee. Then the rest as short lines. End with: want reminders?

## Sources

https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai
