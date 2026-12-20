---
name: in-form16-vs-ais
description: Compare Form 16 TDS and salary with AIS and 26AS to spot missing or wrong TDS credits (Form 16 vs 26AS, TDS mismatch).
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🔍" },
    "india":
      {
        "area": "income-tax",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["salaried"],
        "evidence": "https://www.freepressjournal.in/business/income-tax-refunds-still-stuck-for-many-here-is-why-notices-are-coming-what-you-should-do",
        "checked": "2026-12-19",
      },
  }
---

# Form 16 vs AIS/26AS check

## When to use

- "Form 16 aur 26AS match kar do"
- "Does my Form 16 match my AIS?"
- The user forwards a Form 16 and an AIS or 26AS file.

## What you need

The Form 16 PDF and the AIS or 26AS PDF or JSON for the same year. Point the user to the portal for the AIS and 26AS if they lack them (`in-ais-download`). If the file is unreadable, cut off or password-protected, ask for a clearer copy and the password; do not guess missing numbers.

## Steps

1. From Form 16 read: employer name and TAN, gross salary, taxable income and total TDS.
2. From the AIS or 26AS, find the entries for the same TAN and total the salary reported and TDS credited.
3. Show a table: item, Form 16, AIS or 26AS, difference.
4. Explain likely reasons for a gap without picking one: employer filed late, a wrong PAN, a previous employer's TDS, or an AIS error.
5. For a TDS gap, advise the user to ask the employer to correct its TDS return; for a wrong AIS entry see `in-ais-feedback`. Tell the user to claim only the TDS that the department shows, or to check with a professional.
6. This skill explains what a document says and the official process. For a tax decision, point the user to the linked official page, the official helpline listed there, or a chartered accountant.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Do not keep the user's documents, income figures or login details after the task.

## Reply

Reply in the user's language. First line: matches or differs, with the TDS gap. Then the table lines and the next action.

## Sources

https://www.incometax.gov.in/
https://www.freepressjournal.in/business/income-tax-refunds-still-stuck-for-many-here-is-why-notices-are-coming-what-you-should-do
