---
name: in-mudra-status
description: Track a loan application status on the lender tracker or Udyamimitra (Mudra loan status, application tracking, Jan Samarth).
homepage: https://www.udyamimitra.in/
metadata:
  {
    "openclaw": { "emoji": "📍", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "small-business",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["kirana owners", "shopkeepers"],
        "evidence": "https://ddnews.gov.in/en/pradhan-mantri-mudra-yojana-marks-11-years-%e2%82%b940-07-lakh-crore-loans-sanctioned/",
        "checked": "2026-12-19",
      },
  }
---

# Track a loan application

## When to use

- "Mera loan application kahan tak pahuncha"
- "Check my Udyamimitra application status."
- "What does 'under process' mean for my loan?"

## What you need

Where the user applied (bank, MFI, NBFC or portal), the application or reference number, and the registered mobile number.
For the portal: the user logged in to the OpenClaw browser.

## Steps

1. Ask where the application was made. If it was at a lender, use that lender's own tracker or tell the user to call or visit the branch with the reference number.
2. If it was on https://www.udyamimitra.in/, open it in the browser with the user logged in and go to the application status page. Mudra support on that portal is unconfirmed, so if you cannot find the application, say so.
3. The user types the OTP and captcha. If the site is down, ask the user to retry later; do not retry in a loop.
4. Read the status, date of the last update and any query or document the lender has asked for. Explain the status word in plain terms.
5. If a document is requested, list it and offer help with `in-loan-docs-checklist`.
6. If the status is stuck for long, suggest the user ask the branch manager and check the lender's grievance route on its official site.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the reference number after the check unless the user asks.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Say the current status and date first, then what the lender needs, then the next action.

## Sources

https://www.udyamimitra.in/
https://ddnews.gov.in/en/pradhan-mantri-mudra-yojana-marks-11-years-%e2%82%b940-07-lakh-crore-loans-sanctioned/
