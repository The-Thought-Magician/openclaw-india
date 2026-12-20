---
name: in-nsp-find
description: Find scholarships a student may qualify for on the NSP and state portals by class, category, income and state (scholarship list, SC ST OBC minority).
homepage: https://scholarships.gov.in/All-Scholarships
metadata:
  {
    "openclaw": { "emoji": "🔎", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "school-education",
        "access": "browser_login",
        "languages": ["hi", "en", "bn", "ur"],
        "users": ["parents", "rural", "students"],
        "evidence": "https://news.careers360.com/bihar-post-matric-nmms-sholarship-late-medhasoft-online-application-portal-verification-students-school-documents-required/amp",
        "checked": "2026-12-19",
      },
  }
---

# Find scholarships I qualify for

## When to use

- "SC category ke liye scholarship batao"
- "Minority scholarship kaun si hai"
- "Which scholarships can a Class 10 student in Bihar get?"

## What you need

Class or course, category (SC, ST, OBC, minority, general), annual family income, state, gender if relevant. This works from public pages; no login is needed.

## Steps

1. Ask class, category, income band and state. Do not ask for Aadhaar.
2. Open https://scholarships.gov.in/All-Scholarships in the OpenClaw browser and read the public scheme list. The user does not need to sign in.
3. Match each scheme's stated eligibility (class, category, income limit) to the user's answers. Show only schemes whose printed rules fit. Say 'may qualify' and name the rule you matched.
4. For state schemes, ask the user for the state portal or open the state site the user names. Do not guess a state URL.
5. For each match, give the scheme name, who it is for, the documents it lists and the closing date as shown on the page; if no date is shown, say to check the page.
6. If the page asks for a captcha or OTP, stop and ask the user to enter it. If the site is down or shows a maintenance notice, say so and suggest trying later. If the page layout differs from these steps, describe what you see and follow the on-screen labels.
7. Offer to continue with `in-nsp-apply`.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep income figures or category after the task unless the user asks. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Put the key fact first, then the next action for the user.
Say clearly what you could not confirm and which official page to check.

## Sources

https://scholarships.gov.in/All-Scholarships
https://news.careers360.com/bihar-post-matric-nmms-sholarship-late-medhasoft-online-application-portal-verification-students-school-documents-required/amp
