---
name: in-tn-employee-payslip
description: Check pay slips and GPF balance for Tamil Nadu government employees on Karuvoolam (payslip, GPF, karuvoolam, TN government employee).
homepage: https://www.karuvoolam.tn.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "💼",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "state-tamil-nadu",
      "access": "browser_login",
      "languages": [
        "ta",
        "en"
      ],
      "users": [
        "government employees"
      ],
      "evidence": "https://www.karuvoolam.tn.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Govt employee payslip and GPF

## When to use

- "GPF balance"
- "என் சம்பள சீட்டு பார்க்க வேண்டும்"
- "Mera GPF balance kitna hai"

## What you need

The employee's own login on the portal, and the month or year wanted. Ask for what is missing.

## Steps

1. Open https://www.karuvoolam.tn.gov.in in the OpenClaw browser.
2. Ask the user to log in themselves.
3. Open the pay slip or GPF option and choose the month or year. Read the basic pay, allowances, deductions and net pay, or the GPF balance and last credit.
4. Do not note the employee ID or bank numbers anywhere.
5. If the site is down, shows an error page or a 502/503, stop, say the portal is unavailable, and ask the user to try later; do not retry in a loop.
6. If a captcha or OTP appears, ask the user to type it in the browser themselves; never guess it or bypass it.
7. If the page looks different from these steps or the menu item is missing, say so and point the user to the official page in Sources instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep passwords, OTPs or login details after the task.

## Reply

Net pay or GPF balance first, with month, then the notable deductions.
Reply in the user's language, short, with the key fact first.

## Sources

https://www.karuvoolam.tn.gov.in
