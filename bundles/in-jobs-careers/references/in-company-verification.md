---
name: in-company-verification
description: Check whether a company exists using MCA and GST search and look at the recruiter's email domain (fake job, company check, MCA, GST, offer letter scam).
homepage: https://www.mca.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🔍",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "jobs-careers",
      "access": "browser_login",
      "languages": [
        "en",
        "hi"
      ],
      "users": [
        "job seekers"
      ],
      "evidence": "https://www.businesstoday.in/jobs/story/more-than-9-in-10-job-seekers-encounter-fake-job-offers-542006-2026-07-09",
      "checked": "2026-12-19"
    }
  }
---

# Verify an employer

## When to use

- "is company ke baare me check karo"
- "Is this company real? They sent me an offer letter"
- "recruiter ka email sahi hai kya"

## What you need

The company's full name, and if possible its CIN or GSTIN, the recruiter's email address and the offer text. Ask for what is missing.

## Steps

1. Look at the recruiter email. A company usually writes from its own domain; a free address (such as gmail) or a look-alike domain is a warning sign. Say it is a sign, not proof.
2. Open MCA at https://www.mca.gov.in/ and use its company master data search with the name or CIN. It asks a captcha. If a captcha or OTP appears, stop and ask the user to type it; never guess or bypass it.
3. Open the GST taxpayer search at https://services.gst.gov.in/services/searchtp and search the GSTIN if the company has one. The user types the captcha.
4. Compare the legal name, status and registered address with the offer. Report mismatches.
5. Red flags to point out: any payment asked for the job, training or 'security deposit', interview only on chat apps, no written interview. Tell the user not to pay.
6. A match proves the company exists, not that this offer is real. Suggest the user call the company's official number from its own website.
7. If the page is down, slow or looks different from these steps, tell the user, give the linked official page, and ask them to try later or follow what the page now shows.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Do not keep the user's ID documents. If the offer letter has personal data, do not store it.

## Reply

Reply in the user's language, short. First line: what was found (exists, name mismatch, not found). Then the red flags and the next step.

## Sources

https://www.mca.gov.in/
https://services.gst.gov.in/services/searchtp
https://www.businesstoday.in/jobs/story/more-than-9-in-10-job-seekers-encounter-fake-job-offers-542006-2026-07-09
