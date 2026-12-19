---
name: in-pension-status
description: Check whether a monthly pension was credited and why it is late (meri pension nahi aayi, pension status, SSPY, PFMS, DBT).
homepage: https://pfms.nic.in/
metadata:
  {
    "openclaw": { "emoji": "💰", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["elders", "widows"],
        "evidence": "https://countercurrents.org/2026/10/nsap-pension-hike-falls-far-short-as-elderly-and-widows-left-behind/",
        "checked": "2026-12-19",
      },
  }
---

# Pension payment status

## When to use

- "meri pension nahi aayi"
- "मेरी पेंशन इस महीने क्यों नहीं आई"
- "Check my pension credit status"

## What you need

The pension type and state, and the number used on the portal (pension ID, PPO or registration number). The user logs in and does any OTP or captcha themselves.

## Steps

1. Ask which pension: central government pensioner, or a state social pension (old age, widow, disability). Ask the state.
2. For central pensioners, open https://pensionersportal.gov.in/ ; for Uttar Pradesh social pensions, open https://sspy-up.gov.in/ . For any other state, ask the user for the state social welfare portal or ask the user which portal the pension office gave them, and say to check it.
3. Let the user enter the ID, OTP or captcha, then read the payment status and last credit date the page shows.
4. DBT payment tracking is described on https://pfms.nic.in/ ; open it and use only the status options it shows for the user.
5. If it shows failed or rejected, read the reason and explain the common fixes: Aadhaar not linked to the bank account, account closed, name mismatch, or missing life certificate. Point to the pension office or bank branch.
6. If there is no record, tell the user to ask the pension office or the Gram Panchayat/ward office. You only read; do not file complaints.
7. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves; never guess or bypass it.
8. If the portal is down, slow or the page looks different from these steps, do not guess: tell the user, give the official link and ask them to try later or check the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.


## Reply

Answer in the user's language, short, with the key fact first, then the next action.


## Sources

https://pfms.nic.in/
https://sspy-up.gov.in/
https://pensionersportal.gov.in/
