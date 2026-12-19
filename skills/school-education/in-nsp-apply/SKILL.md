---
name: in-nsp-apply
description: Apply on the National Scholarship Portal: registration, OTR, documents, application and tracking (NSP, scholarship form, OTR, Aadhaar OTP).
homepage: https://scholarships.gov.in
metadata:
  {
    "openclaw": { "emoji": "🎒", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "school-education",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["parents", "students"],
        "evidence": "https://news.careers360.com/bihar-post-matric-nmms-sholarship-late-medhasoft-online-application-portal-verification-students-school-documents-required/amp",
        "checked": "2026-12-19",
      },
  }
---

# Apply on NSP

## When to use

- "NSP pe apply kaise karna hai"
- "How do I get my OTR on the scholarship portal?"

## What you need

Student's Aadhaar-linked mobile, bank account with Aadhaar seeding, income and caste certificate if required, previous marksheet, institute details. Rules vary by scheme; read the scheme page before starting.

## Steps

1. Open the OpenClaw browser on the user's machine. The user signs in themselves; never ask for or keep a password. Open https://scholarships.gov.in.
2. Registration: the user chooses the One Time Registration (OTR) option. The Aadhaar OTP goes to the user's phone; the user types it.
3. Log in with the OTR number or application ID. Pick the scheme from the list the user qualifies for (see `in-nsp-find`). Read the scheme's eligibility and documents on the page to the user.
4. Fill the form with the details the user gave: personal details, bank account, institute, course, previous marks, income and category. Leave doubtful fields for the user.
5. Upload documents in the size and format the page states.
6. If the page asks for a captcha or OTP, stop and ask the user to enter it. If the site is down or shows a maintenance notice, say so and suggest trying later. If the page layout differs from these steps, describe what you see and follow the on-screen labels.
7. Before final submit, show every field. After submit, the user should print or save the application and note the application ID.
8. Remind the user that institute and state verification follow; use `in-nsp-status` to track.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the bank account number, Aadhaar number or OTR password after the task. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Put the key fact first, then the next action for the user.
Say clearly what you could not confirm and which official page to check.

## Sources

https://scholarships.gov.in
https://news.careers360.com/bihar-post-matric-nmms-sholarship-late-medhasoft-online-application-portal-verification-students-school-documents-required/amp
