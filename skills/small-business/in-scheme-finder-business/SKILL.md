---
name: in-scheme-finder-business
description: Match a small business profile to central and state schemes and subsidies (sarkari yojana, MyScheme, Udyam, loan, subsidy).
homepage: https://www.myscheme.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🔎" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en", "or", "bn"],
        "users": ["rural", "sc-st", "shopkeepers", "women"],
        "evidence": "https://udyamregistration.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Government scheme finder for business

## When to use

- "Mere liye kaun si sarkari yojana hai"
- "Which schemes can a woman-run tailoring unit use?"
- "Odisha mein chhote vyapar ke liye yojana"

## What you need

The user's business type, state, age, gender, category (general, SC, ST, OBC), whether they have Udyam registration, and what they need (loan, training, equipment, market).
Ask for what is missing.

## Steps

1. Build a short profile from the answers. Do not ask for Aadhaar, PAN or bank numbers.
2. Open https://www.myscheme.gov.in/ with web_fetch and use its scheme search and filters (state, category, occupation). There is no open API. For business registration, https://udyamregistration.gov.in/ is the official Udyam page.
3. Pick the schemes that match. For each, give the name, what it gives, who is eligible, and the official page link. Quote the details from the page and not from memory.
4. Rank them: the best two or three first, with a one-line reason each. Say if the eligibility is unclear and what to check.
5. Say which schemes have their own skill in this pack, for example `in-mudra-eligibility`, `in-pmegp-subsidy`, `in-standup-india-2`, `in-svanidhi-apply-renew`, `in-pm-vishwakarma-2`.
6. If the site is down or changed, say so and give the links. Remind the user that schemes change and the official page decides.

## Privacy

Do not keep identity numbers.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
List the top schemes first with one line each, then the first step for the best one.

## Sources

https://www.myscheme.gov.in/
https://udyamregistration.gov.in/
