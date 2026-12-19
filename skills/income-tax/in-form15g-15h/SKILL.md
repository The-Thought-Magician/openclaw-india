---
name: in-form15g-15h
description: Decide if Form 15G or 15H fits and help prepare it to stop TDS on FD interest (Form 15G, Form 15H, FD TDS, senior citizen).
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📄" },
    "india":
      {
        "area": "income-tax",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["elders", "students", "women"],
        "evidence": "https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions",
        "checked": "2026-12-19",
      },
  }
---

# Form 15G and 15H helper

## When to use

- "Bank FD ka TDS kaise roku?"
- "Which form do I give the bank to avoid TDS, 15G or 15H?"
- "Senior citizen hoon, TDS na kate, form kaun sa?"

## What you need

The user's age group, total estimated income for the year, interest expected, and the bank and FD details (the user types the account number to the bank, you only need the last four digits). There is no portal API; the form goes to the bank.

## Steps

1. Explain that Form 15G is for individuals below 60 and Form 15H for those 60 or older, and that both need the total tax on estimated income to be nil. Ask the user to check the conditions on https://www.incometax.gov.in/.
2. Ask for the user's estimated total income for the year and whether the interest exceeds the exemption limit; check it with the user's numbers.
3. If eligible, list the fields the form asks for: name, PAN, status, year, income details, and the amount of interest. Fill a draft in chat for the user to copy; the user signs it.
4. Tell the user to submit the signed form at the bank branch or its online channel; these steps differ by bank, so ask the bank.
5. Say a fresh form is needed each year and that a false declaration can bring penalty.
6. This skill explains what a document says and the official process. For a tax decision, point the user to the linked official page, the official helpline listed there, or a chartered accountant.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Do not keep the user's documents, income figures or login details after the task.

## Reply

Reply in the user's language. First line: 15G or 15H, or not eligible. Then the draft fields and the next action.

## Sources

https://www.incometax.gov.in/
https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions
