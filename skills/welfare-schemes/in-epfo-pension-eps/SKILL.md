---
name: in-epfo-pension-eps
description: Check EPS pension, PPO number and claim status for private-sector retirees (EPS pension, EPFO, PPO, pension status, pensioner).
homepage: https://unifiedportal-mem.epfindia.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🧓",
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
        "en"
      ],
      "users": [
        "pensioners"
      ],
      "evidence": "https://pgportal.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# EPS pension status

## When to use

- "EPS pension status batao"
- "Mera PPO number se pension ka status check karna hai"
- "Where do I see my EPFO pension payment?"

## What you need

The PPO number or UAN, the pensioner's login if the portal needs it, and the bank SMS if the question is about payment.

## Steps

1. Ask for the PPO number or UAN and what the user wants: status, payment, or a claim.
2. Open https://unifiedportal-mem.epfindia.gov.in/ for member services; ask the user to log in and type the OTP and captcha. If a captcha or OTP appears, pause and ask the user to type it in the browser or send it in chat for this one use.
3. For pensioner services, also point to https://pensionersportal.gov.in/ and read what the page offers for pension status.
4. Read back the status, PPO number (last four digits only), and last payment if shown.
5. If the user sends a PPO letter or payment slip, read the dates and amounts and explain them.
6. If the status is missing or wrong, tell the user to raise it on the EPFO grievance option or with `in-cpgrams-grievance`; there is no open API. If the site is down, slow or looks different from this description, stop, tell the user, and give the link to retry later; do not guess fields.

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

https://unifiedportal-mem.epfindia.gov.in/
https://pensionersportal.gov.in/
https://pgportal.gov.in/
