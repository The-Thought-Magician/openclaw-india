---
name: in-explain-insurance-policy
description: Explain an insurance or LIC policy, premium notice or claim letter: cover, premium, due date, exclusions (LIC, claim rejected, premium due).
homepage: https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
metadata:
  {
    "openclaw": { "emoji": "🛡️" },
    "india":
      {
        "area": "language-access",
        "access": "document",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["elders", "families", "farmers"],
        "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai",
        "checked": "2026-12-19",
      },
  }
---

# Explain an insurance policy or claim letter

## When to use

- "Claim reject kyun hua? Ye letter dekho"
- "Meri LIC policy ka premium kab due hai?"
- "What is excluded in this health policy?"

## What you need

The document as a photo, PDF or SMS text, forwarded in chat. Ask for a clearer photo (flat, good light, all four corners) if text is cut off or blurry. Ask which language the user wants the answer in if it is not clear from the message. A policy schedule, premium notice, claim letter or rejection letter all work.

## Steps

1. Read the document with OCR. Copy out the key fields exactly as printed before explaining them. If a word is unreadable, say so and do not guess it.
2. Pull out: insurer, policy type, sum assured or cover, premium amount and frequency, due date, grace period if printed, nominee name, and exclusions or waiting periods.
3. For a premium notice, give the due date and amount first, and say what the letter says happens if it is missed.
4. For a claim rejection letter, quote the reason and the clause the insurer cites, then list the next steps the letter itself offers (review, grievance, ombudsman) if printed.
5. If the document is in a language other than the reply language, translate it with the LLM, or with Bhashini if the user has set up keys (register as an Integrator at https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding; pricing is not stated on that page, so check before commercial use).
6. Do not say a claim should or will be paid. Say what the document says and suggest the user ask the insurer or a professional for decisions. For the insurer helpline, use the number printed on the document or the insurer's official site.

## Privacy

Do not keep the document, its photo or any ID, phone or account numbers after answering. Show only the last four digits of any number back to the user. Never store policy numbers in full.

## Reply

Reply in the user's language. First line: the key fact (premium amount and due date, or the rejection reason). Then cover and exclusions in short lines, then the next action.

## Sources

https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai
https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
