---
name: in-scheme-discovery
description: Ask a few questions and list central and state schemes you may qualify for, with documents needed (sarkari yojana, myScheme, eligibility).
homepage: https://www.myscheme.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🧭", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi", "en", "mr"],
        "users": ["everyone"],
        "evidence": "https://www.myscheme.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Which schemes am I eligible for?

## When to use

- "mere liye kaunsi sarkari yojana hai"
- "Mujhe kisan aur beti ke liye yojana batao"
- "What government schemes can I get?"

## What you need

State, age, gender, occupation, rough yearly family income, category (SC, ST, OBC, minority) if the user wants, disability, and student or farmer status.
Ask only what is needed.

## Steps

1. Ask the questions above one or two at a time and note the answers.
2. myScheme at https://www.myscheme.gov.in/ has no open API and its terms bar bots and scrapers, so do not scrape it. The user browses it; you guide.
3. Tell the user which filters to select on the myScheme site: state, gender, age, occupation, category.
4. From your own knowledge list possible schemes only as "may be worth checking", and tell the user to open each scheme page on myScheme to confirm eligibility.
5. For each, say the document types usually needed and who to ask; use `in-scheme-document-checklist` for detail.
6. Do not promise eligibility or amounts.
7. If a captcha, OTP or login screen appears, stop and ask the user to enter it themselves. If the page is down, shows an error or no longer matches these steps, say so, do not guess, and send the user to the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep ration card, application or enrolment numbers after the task unless the user asks.

## Reply

Answer in the user's language, short, with the key fact first (status, list or answer), then the next action.
Say plainly when you could not confirm something and link the official page.

## Sources

https://www.myscheme.gov.in/
