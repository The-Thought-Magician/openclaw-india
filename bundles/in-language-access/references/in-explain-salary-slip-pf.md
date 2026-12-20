---
name: in-explain-salary-slip-pf
description: Explain salary slip deductions and an EPF passbook in plain words: PF, TDS, professional tax, net pay (salary slip, PF kitna kata, EPFO).
homepage: https://www.epfindia.gov.in
metadata:
  {
    "openclaw": { "emoji": "🧾" },
    "india":
      {
        "area": "language-access",
        "access": "document",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["salaried", "workers"],
        "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai",
        "checked": "2026-12-19",
      },
  }
---

# Explain a salary slip and PF passbook

## When to use

- "Salary slip mein PF kitna kata?"
- "Meri PF passbook mein kya likha hai?"
- "Why is my take-home less than my CTC?"

## What you need

The document as a photo, PDF or SMS text, forwarded in chat. Ask for a clearer photo (flat, good light, all four corners) if text is cut off or blurry. Ask which language the user wants the answer in if it is not clear from the message. A salary slip PDF or photo, or an EPF passbook download.

## Steps

1. Read the document with OCR. Copy out the key fields exactly as printed before explaining them. If a word is unreadable, say so and do not guess it.
2. On a salary slip, list earnings (basic, HRA, allowances), then deductions (PF, professional tax, TDS or income tax, other) and the net pay. Check that earnings minus deductions equals net pay and say if it does not.
3. Explain each deduction in one plain sentence. Say that the exact PF rate and any ceiling come from the employer and EPFO rules; link https://www.epfindia.gov.in and say to check it.
4. On an EPF passbook, list for each month the employee share, employer share and pension share if shown, and the running balance. Point out any month with no entry.
5. Do not give tax advice. For tax questions, point to a chartered accountant or the Income Tax department site.
6. If the document is in a language other than the reply language, translate it with the LLM, or with Bhashini if the user has set up keys (register as an Integrator at https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding; pricing is not stated on that page, so check before commercial use).

## Privacy

Do not keep the document, its photo or any ID, phone or account numbers after answering. Show only the last four digits of any number back to the user. Never keep the UAN or account numbers in full.

## Reply

Reply in the user's language. First line: net pay and total deductions. Then one line per deduction. End with the next action, such as which month to ask HR about.

## Sources

https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai
https://www.epfindia.gov.in
