---
name: in-mgnrega-job-card-2
description: Check an MGNREGA job card, attendance and wage payment status (NREGA job card, mazdoori, muster roll, नरेगा जॉब कार्ड, wage payment).
homepage: https://nrega.nic.in/
metadata:
  {
    "openclaw": {
      "emoji": "📒",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "welfare-schemes",
      "access": "browser_login",
      "languages": [
        "hi"
      ],
      "users": [
        "rural workers"
      ],
      "evidence": "https://pgportal.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# MGNREGA job card and payment

## When to use

- "MGNREGA ki mazdoori kab milegi"
- "नरेगा जॉब कार्ड देखना है"
- "Check my NREGA wages"

## What you need

State, district, block, gram panchayat and job card number or worker name.

## Steps

1. Ask for the state, district, block, panchayat and job card number.
2. Open https://nrega.nic.in/ in the browser and find the public reports (job card and muster roll views); these show without login. There is no API.
3. The site returned HTTP 503 on 2026-12-19; if it is down, say so and give the link to retry later. Do not guess data.
4. Select state, district, block and panchayat as the report asks and ask the user to type any captcha. If a captcha or OTP appears, pause and ask the user to type it in the browser or send it in chat for this one use.
5. Find the job card and read the worker's days worked and the payment status shown. Give the days and amounts only as shown.
6. If wages are pending, tell the user to ask the programme officer and note the dates; offer `in-dbt-status` for payments and `in-cpgrams-grievance` or the helpline on the NREGA site if delayed.
7. If a name is missing from the job card, tell the user to ask the gram panchayat. If the site is down, slow or looks different from this description, stop, tell the user, and give the link to retry later; do not guess fields.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, captcha text, login details or copies of documents after the task.

## Reply

Answer in the user's language, short.
First line: the key fact (status, eligibility, or what to do first).
Then the next action and the official link. Say plainly when the user must check the official page or visit an office.

## Sources

https://nrega.nic.in/
https://pgportal.gov.in/
