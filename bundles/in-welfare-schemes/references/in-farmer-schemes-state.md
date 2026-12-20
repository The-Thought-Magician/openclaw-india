---
name: in-farmer-schemes-state
description: Find central and state farm schemes for seed, drip irrigation or a tractor by land size and crop (kisan yojana, subsidy, krishi yojana).
homepage: https://pgportal.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🌾"
    },
    "india": {
      "area": "welfare-schemes",
      "access": "document",
      "languages": [
        "hi",
        "mr",
        "kn"
      ],
      "users": [
        "farmers"
      ],
      "evidence": "https://www.myscheme.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# State farmer subsidy discovery

## When to use

- "Kisano ke liye kya yojana hai"
- "Mazya shetasathi konti yojana aahe?"
- "What subsidy can I get for drip irrigation in Karnataka?"

## What you need

State, land size, crop, owner or tenant, and what is needed (seed, irrigation, machine, loan).

## Steps

1. Ask the state, land holding, crop, ownership and the need.
2. Do not scrape myScheme. Tell the user to search https://www.myscheme.gov.in/ with filters for state and farmer, or open the state's agriculture department site.
3. Name only schemes you can confirm on an official page the user or you open. List each with its link and what it covers.
4. For each scheme, say what the page lists for eligibility and documents; if unsure, say to check the page. Do not state subsidy percentages.
5. Point to the land record skill `in-land-record-check` and the loan skill `in-kcc-apply-2` where they apply.
6. Say that the nearest agriculture office or CSC can confirm the current application window.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, captcha text, login details or copies of documents after the task.

## Reply

Answer in the user's language, short.
First line: the key fact (status, eligibility, or what to do first).
Then the next action and the official link. Say plainly when the user must check the official page or visit an office.

## Sources

https://www.myscheme.gov.in/
https://pgportal.gov.in/
