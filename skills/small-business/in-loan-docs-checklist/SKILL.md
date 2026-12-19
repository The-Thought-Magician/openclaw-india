---
name: in-loan-docs-checklist
description: List the documents a bank asks for a small business loan by loan type (loan documents, KYC, address proof, ITR, bank statement, Mudra).
homepage: https://www.mudra.org.in/
metadata:
  {
    "openclaw": { "emoji": "📋" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["kirana owners", "shopkeepers"],
        "evidence": "https://ddnews.gov.in/en/pradhan-mantri-mudra-yojana-marks-11-years-%e2%82%b940-07-lakh-crore-loans-sanctioned/",
        "checked": "2026-12-19",
      },
  }
---

# Loan document checklist

## When to use

- "Loan ke liye kaun se kagaz chahiye"
- "What documents do I need for a working-capital loan for my shop?"
- The user lists the papers they have and asks what is missing.

## What you need

The loan type (new business, working capital, equipment, Mudra), the user's kind of business, and the papers the user already has.
If the loan type is unknown, ask one short question.

## Steps

1. Check https://www.mudra.org.in/ for the current Mudra norms with web_fetch. Banks add their own requirements, so tell the user the lender has the final list.
2. Build the checklist in groups: identity (Aadhaar, PAN), address proof, business proof (Udyam registration, GST registration, shop licence, partnership deed or incorporation papers where they apply), financial proof (bank statements, ITR, GST returns, balance sheet where asked), and loan-specific papers (quotations for equipment, project report for a new unit).
3. Mark each item as have, missing or not needed, using what the user told you. For a missing item, say where it is normally obtained.
4. If the user sends a document, check that the name, address and dates match across papers and flag mismatches that banks usually query.
5. If the page is down or changed, give the link and say to confirm the list at the bank branch.

## Privacy

Do not keep copies of the documents the user sends.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
List what is missing first, then what the user already has, then where to get each missing paper.

## Sources

https://www.mudra.org.in/
https://ddnews.gov.in/en/pradhan-mantri-mudra-yojana-marks-11-years-%e2%82%b940-07-lakh-crore-loans-sanctioned/
