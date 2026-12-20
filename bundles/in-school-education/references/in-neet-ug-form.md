---
name: in-neet-ug-form
description: Walk through the NEET UG application on the NTA site: registration, photo spec, city choice and fee (NEET form, NTA, photo size, application).
homepage: https://neet.nta.nic.in
metadata:
  {
    "openclaw": { "emoji": "📝", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "school-education",
        "access": "browser_login",
        "languages": ["hi", "en", "ta", "te", "bn"],
        "users": ["parents", "students"],
        "evidence": "https://news.careers360.com/neet-ug-2026-exam-concludes-top-mbbs-colleges-aiims-cutoff-650-score-expected-nta-cities-admission-ranks-22-79-lakh-aiims/amp",
        "checked": "2026-12-19",
      },
  }
---

# NEET UG application help

## When to use

- "NEET ka form kaise bharu"
- "NEET photo size"
- "How do I register for NEET UG?"

## What you need

The candidate's name, date of birth, mobile and email, Class 10 and 12 details, category certificate if any, scanned photo and signature, and a payment method the user will use. Check the current bulletin on https://neet.nta.nic.in for photo spec, fee and dates; do not state them from memory.

## Steps

1. Open the OpenClaw browser on the user's machine. The user signs in themselves; never ask for or keep a password. Open https://neet.nta.nic.in and read the current information bulletin and dates.
2. Read out the eligibility and the photo and signature specification from the bulletin. If the user's files do not match, use the `in-nta-photo-signature-resizer` skill.
3. Registration: the user enters name, mobile, email and password; the OTP goes to the user. Aadhaar eKYC, if the page offers it, needs the user's OTP; the user types it.
4. Fill the form fields only with details the user gave. Choose exam cities in the user's order of preference; ask, do not pick.
5. Upload the photo, signature and certificate as the page requires. On an upload error, read the message and fix only that file.
6. If the page asks for a captcha or OTP, stop and ask the user to enter it. If the site is down or shows a maintenance notice, say so and suggest trying later. If the page layout differs from these steps, describe what you see and follow the on-screen labels.
7. At the payment page, show the fee and mode, then let the user pay. Tell the user to download and keep the confirmation page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the application number, password or Aadhaar after the task. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Put the key fact first, then the next action for the user.
Say clearly what you could not confirm and which official page to check.

## Sources

https://neet.nta.nic.in
https://news.careers360.com/neet-ug-2026-exam-concludes-top-mbbs-colleges-aiims-cutoff-650-score-expected-nta-cities-admission-ranks-22-79-lakh-aiims/amp
