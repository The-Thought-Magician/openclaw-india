---
name: in-mudra-apply
description: Prepare a Mudra loan application and documents, and apply through a bank or the Udyamimitra portal, pausing before submit (PMMY, Mudra, Shishu, Kishor).
homepage: https://www.udyamimitra.in/
metadata:
  {
    "openclaw": { "emoji": "🏦", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "small-business",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["kirana owners", "shopkeepers", "women"],
        "evidence": "https://ddnews.gov.in/en/pradhan-mantri-mudra-yojana-marks-11-years-%e2%82%b940-07-lakh-crore-loans-sanctioned/",
        "checked": "2026-12-19",
      },
  }
---

# Apply for a Mudra loan

## When to use

- "Mudra loan apply karna hai"
- "Help me apply for a Mudra loan for my tailoring shop."
- "Which documents do I take to the bank for Mudra?"

## What you need

The business type and address, the loan amount and what it is for, the user's identity and address proof, business proof (Udyam, GST or shop licence if any), and bank statements.
For the portal: the user's own login and mobile for OTP.

## Steps

1. Tell the user the routes: apply at a bank, MFI or NBFC branch, or use https://www.udyamimitra.in/ (SIDBI loan portal). The portal home page did not list Mudra on 2026-12-19, so confirm Mudra support there before starting; if it is absent, prepare the papers for the branch visit.
2. Use `in-mudra-eligibility` to pick the category and `in-loan-docs-checklist` for the papers. Prepare a short business note: what the business does, what the money buys, expected monthly sales.
3. If the portal does offer Mudra, open it in the browser with the user logged in. Fill only what the user gave. Leave unknown fields blank and ask.
4. The user types the OTP and captcha. If the portal is down or the form changed, tell the user and offer the branch route.
5. Stop at the final review page. Show every field and attachment, then follow the Approval rule.
6. After submission, give the user the application number shown and tell them to note it for `in-mudra-status`.
7. Never promise approval or a rate. Loan terms are set by the lender; point the user to the lender.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep identity or bank documents. Keep only the application number if the user agrees.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Say whether the application is ready or submitted, give the application number if any, then the next step.

## Sources

https://www.udyamimitra.in/
https://www.mudra.org.in/
https://ddnews.gov.in/en/pradhan-mantri-mudra-yojana-marks-11-years-%e2%82%b940-07-lakh-crore-loans-sanctioned/
