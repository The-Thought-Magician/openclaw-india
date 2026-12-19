---
name: in-ayushman-eligibility
description: Check if a family is covered under Ayushman Bharat PM-JAY, Rs 5 lakh cover (eligibility, Ayushman card, PM-JAY, 14555, golden card).
homepage: https://beneficiary.nha.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "✅",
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
        "hi",
        "ta"
      ],
      "users": [
        "elders",
        "poor families"
      ],
      "evidence": "https://newsonair.gov.in/ab-pm-jay-achieves-historic-milestone-of-50-crore-ayushman-cards-reinforcing-indias-commitment-to-universal-health-coverage/",
      "checked": "2026-12-19"
    }
  }
---

# Ayushman Bharat eligibility check

## When to use

- "Ayushman card ke liye eligible hoon?"
- "Is my family covered under Ayushman Bharat?"
- "எனக்கு ஆயுஷ்மான் அட்டை கிடைக்குமா?"

## What you need

The user's mobile number or name and state, and the user's own login. Ask them to type the OTP.

## Steps

1. Ask the state and the family member to check.
2. Open https://beneficiary.nha.gov.in/ and ask the user to log in with their mobile number and type the OTP. If a captcha or OTP appears, pause and ask the user to type it in the browser or send it in chat for this one use.
3. Search by the option the page gives (for example name and state) and read the result: eligible or not, and the family members listed.
4. Explain the result. The cover is Rs 5 lakh per family, and some states add more (Rs 10 lakh in some); check https://pmjay.gov.in/ for the user's state.
5. If not found, say that a state scheme may cover them and ask them to call 14555 or visit a CSC or empanelled hospital help desk.
6. If eligible, offer the `in-ayushman-card-download` skill. If the site is down, slow or looks different from this description, stop, tell the user, and give the link to retry later; do not guess fields.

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

https://beneficiary.nha.gov.in/
https://pmjay.gov.in/
https://newsonair.gov.in/ab-pm-jay-achieves-historic-milestone-of-50-crore-ayushman-cards-reinforcing-indias-commitment-to-universal-health-coverage/
