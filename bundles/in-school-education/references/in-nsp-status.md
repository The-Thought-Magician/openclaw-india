---
name: in-nsp-status
description: Check NSP application, verification and payment status and explain failures like Aadhaar seeding or NPCI mapping (scholarship payment failed).
homepage: https://scholarships.gov.in
metadata:
  {
    "openclaw": { "emoji": "💸", "requires": { "config": ["browser.enabled"] } },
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

# Scholarship status and payment failed fix

## When to use

- "Scholarship ka paisa nahi aaya"
- "Payment Failed dikha raha hai"
- "Why is my scholarship application still pending?"

## What you need

The NSP application ID and the student's login (the user signs in). Also ask which bank the student uses.

## Steps

1. Open the OpenClaw browser on the user's machine. The user signs in themselves; never ask for or keep a password. Open https://scholarships.gov.in and go to the application status page.
2. Read the status shown: application, institute verification, state or ministry verification, payment. Say which stage is pending and who acts next.
3. If it shows rejected or a defect, read the remark and tell the user what the remark asks.
4. If payment failed, read the reason. If it points to Aadhaar seeding or NPCI mapping, explain that the student's bank account must be linked to Aadhaar for payments. Tell the user to ask the bank branch, and to check the mapping on https://www.npci.org.in/ using the page's own instructions.
5. Do not promise a payment date. Say that the institute or state may still need to act.
6. If the page asks for a captcha or OTP, stop and ask the user to enter it. If the site is down or shows a maintenance notice, say so and suggest trying later. If the page layout differs from these steps, describe what you see and follow the on-screen labels.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the bank account number or Aadhaar after the task. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Put the key fact first, then the next action for the user.
Say clearly what you could not confirm and which official page to check.

## Sources

https://scholarships.gov.in
https://www.npci.org.in/
https://news.careers360.com/bihar-post-matric-nmms-sholarship-late-medhasoft-online-application-portal-verification-students-school-documents-required/amp
