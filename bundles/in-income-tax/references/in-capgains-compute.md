---
name: in-capgains-compute
description: Read a broker or mutual fund statement and compute STCG/LTCG with grandfathering (capital gains, CAS, CAMS, KFintech, P&L).
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📈" },
    "india":
      {
        "area": "income-tax",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["investors"],
        "evidence": "https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions",
        "checked": "2026-12-19",
      },
  }
---

# Capital gains from statements

## When to use

- "Mutual fund ka capital gain nikalo"
- "Compute my share sale capital gains from this P&L"
- The user forwards a CAS from CAMS or KFintech, or a broker P&L file.

## What you need

The consolidated account statement (CAS) or broker P&L for the financial year, plus the purchase date and cost for older holdings if not shown. Ask for them if missing. If the file is unreadable, cut off or password-protected, ask for a clearer copy and the password; do not guess missing numbers.

## Steps

1. Read each sale: asset, buy date, sell date, buy cost, sale value, units.
2. Work out the holding period and classify as short term or long term using the holding rules on the official page. If unsure of a rule or rate, say to check https://www.incometax.gov.in/ and do not guess.
3. For equity bought before 31 January 2018, explain that grandfathering uses the fair market value on that date as a cost floor, and ask the user for that value if the statement lacks it.
4. Compute gain or loss per sale and the total for short and long term separately. Show the working so the user can check it. Mark results as estimates.
5. Tell the user where it goes in the return (capital gains schedule, ITR-2 or later) and suggest `in-file-itr2-capgains`. Suggest comparing with AIS and 26AS.
6. This skill explains what a document says and the official process. For a tax decision, point the user to the linked official page, the official helpline listed there, or a chartered accountant.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Do not keep the user's documents, income figures or login details after the task.

## Reply

Reply in the user's language. First line: total short-term and long-term gain or loss. Then the workings and the next action.

## Sources

https://www.incometax.gov.in/
https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions
