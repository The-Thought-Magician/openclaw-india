---
name: in-scholarship-nsp
description: Find scholarships for SC, ST, OBC and minority students and check NSP application status (scholarship status, National Scholarship Portal, OTR).
homepage: https://scholarships.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🎓", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["students"],
        "evidence": "https://pgportal.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Scholarship portal (NSP)

## When to use

- "scholarship kab milegi"
- "NSP status kaise dekhein"
- "Which scholarships can I apply for on NSP?"

## What you need

Student name, course, state, category, and for status check the application ID or OTR number, and the user's login.
The NSP login uses a captcha.

## Steps

1. Open https://scholarships.gov.in/ and look at the list of schemes and the dates shown there. Quote only what the page states.
2. For scheme matching, ask the user to browse myScheme (https://www.myscheme.gov.in/); it has no open API and scraping is barred.
3. For status, use the student login or the application status option; the user enters the captcha and OTP.
4. Read the stage: submitted, verified by institute, verified by district or state nodal officer, approved or rejected, and any remark.
5. If the application is stuck at institute verification, tell the user to ask the institute nodal officer; for grievances use the portal's helpdesk or https://pgportal.gov.in/.
6. If the portal is slow or down, say so and ask the user to retry later.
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

https://scholarships.gov.in/
https://www.myscheme.gov.in/
https://pgportal.gov.in/
