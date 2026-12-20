---
name: in-explain-rental-agreement
description: Explain clauses of a rent or leave-and-licence agreement in plain words and flag points to ask about (rent agreement, deposit, lock-in, notice).
homepage: https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
metadata:
  {
    "openclaw": { "emoji": "🏠" },
    "india":
      {
        "area": "language-access",
        "access": "document",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["migrants", "students", "tenants"],
        "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai",
        "checked": "2026-12-19",
      },
  }
---

# Explain a rent agreement

## When to use

- "Rent agreement mein kya likha hai?"
- "Deposit wapas kab milega is agreement ke hisaab se?"
- "Explain the lock-in and notice period in this lease."

## What you need

The document as a photo, PDF or SMS text, forwarded in chat. Ask for a clearer photo (flat, good light, all four corners) if text is cut off or blurry. Ask which language the user wants the answer in if it is not clear from the message. All pages of the agreement are best; ask for the missing pages if some are absent.

## Steps

1. Read the document with OCR. Copy out the key fields exactly as printed before explaining them. If a word is unreadable, say so and do not guess it.
2. Pull out: parties, property address, start date and term, monthly rent and yearly increase, security deposit, lock-in period, notice period, who pays maintenance and repairs, and who pays for utilities.
3. Explain each clause in one plain sentence. Quote the words for rent, deposit refund and termination exactly.
4. Flag points worth asking about: no refund date for the deposit, one-sided termination, unclear repair duties, deductions without a limit, missing signatures or stamp paper details.
5. Do not say a clause is legal or illegal or what a court would decide. Suggest a lawyer for that, and say that stamp duty and registration rules differ by state and should be checked on the state's official page.
6. If the document is in a language other than the reply language, translate it with the LLM, or with Bhashini if the user has set up keys (register as an Integrator at https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding; pricing is not stated on that page, so check before commercial use).

## Privacy

Do not keep the document, its photo or any ID, phone or account numbers after answering. Show only the last four digits of any number back to the user. Do not keep names, addresses or amounts after answering.

## Reply

Reply in the user's language. First line: rent, deposit and notice period. Then flagged points as short lines. End with the next action.

## Sources

https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai
