---
name: in-mudra-eligibility
description: Tell which Mudra loan category (Shishu, Kishor, Tarun, Tarun Plus) fits your need and what documents the bank will ask (PMMY, Mudra loan, dukaan loan).
homepage: https://www.mudra.org.in/
metadata:
  {
    "openclaw": { "emoji": "🧾" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en", "ta", "bn", "mr"],
        "users": ["artisans", "kirana owners", "shopkeepers", "vendors", "women"],
        "evidence": "https://ddnews.gov.in/en/pradhan-mantri-mudra-yojana-marks-11-years-%e2%82%b940-07-lakh-crore-loans-sanctioned/",
        "checked": "2026-12-19",
      },
  }
---

# Mudra loan eligibility

## When to use

- "Mudra loan kitna milega"
- "Dukaan ke liye 2 lakh ka loan"
- "Which Mudra category suits my small bakery?"

## What you need

The business type, whether it is new or running, the amount needed and its use, and whether the user already has a loan.
If the amount is missing, ask.

## Steps

1. Open https://www.mudra.org.in/ with web_fetch and read the current category names and loan limits for Shishu, Kishor, Tarun and Tarun Plus. Do not quote limits from memory; give the figures the page shows with its date, or the link if it cannot be read.
2. Match the user's stated amount to a category. If the amount sits on a boundary, say so and say the lender decides.
3. Check who qualifies in plain words: non-farm small businesses in manufacturing, trading or services, and allied activities. Say the bank checks credit history and the business plan.
4. List the documents the bank will ask for using the `in-loan-docs-checklist` skill: identity, address, business proof, bank statements, quotations for equipment.
5. Say that Mudra loans are given by banks, MFIs and NBFCs, and that the lender sets the interest rate. Tell the user a collateral-free loan up to the Mudra limit may apply but the lender confirms.
6. If the user asks to apply, move to `in-mudra-apply`.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Give the category that fits first, then why, then the documents to carry.

## Sources

https://www.mudra.org.in/
https://ddnews.gov.in/en/pradhan-mantri-mudra-yojana-marks-11-years-%e2%82%b940-07-lakh-crore-loans-sanctioned/
