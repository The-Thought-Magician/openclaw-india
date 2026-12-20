---
name: in-form16-explain
description: Read a Form 16 PDF and explain gross salary, deductions and TDS in plain words, and flag errors (Form 16, Part A, Part B, TDS certificate).
homepage: https://traces.tdscpc.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📑" },
    "india":
      {
        "area": "income-tax",
        "access": "document",
        "languages": ["hi", "en", "ta", "te"],
        "users": ["first-time-filers", "salaried"],
        "evidence": "https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions",
        "checked": "2026-12-19",
      },
  }
---

# Explain my Form 16

## When to use

- "Yeh meri Form 16 hai, samjhao"
- "Form 16 ke Part B me kya hai?"
- "What does Form 16 Part A show?"

## What you need

The Form 16 PDF, both Part A and Part B if available. If the file is unreadable, cut off or password-protected, ask for a clearer copy and the password; do not guess missing numbers.

## Steps

1. Read Part A: employer name and TAN, employee PAN (show the last four characters only), period, and TDS deducted and deposited quarter by quarter.
2. Read Part B: gross salary, allowances exempt, deductions under Chapter VI-A, total taxable income, tax payable, and tax deducted.
3. Explain each line in one plain sentence. Say which regime the document uses.
4. Flag oddities: the total of Part A TDS differs from Part B, the name or PAN looks off, a deduction the user did not claim, or income from a previous employer missing.
5. Suggest checking 26AS and AIS for the same TDS (`in-form16-vs-ais`). For the filing, see `in-file-itr1-salaried`.
6. This skill explains what a document says and the official process. For a tax decision, point the user to the linked official page, the official helpline listed there, or a chartered accountant.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Do not keep the user's documents, income figures or login details after the task.

## Reply

Reply in the user's language. First line: taxable salary and TDS deducted. Then one line per part and the flags and next action.

## Sources

https://traces.tdscpc.gov.in/
https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions
