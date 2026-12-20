---
name: in-lpg-subsidy-check
description: Check why the LPG subsidy DBT has not arrived and how to link the bank account (LPG subsidy, gas subsidy, MyLPG, DBTL, PAHAL).
homepage: https://mylpg.in/
metadata:
  {
    "openclaw": {
      "emoji": "🔥",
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
        "households"
      ],
      "evidence": "https://pgportal.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# LPG subsidy not received

## When to use

- "Gas subsidy nahi aa rahi"
- "Why is my LPG subsidy not credited?"

## What you need

The LPG distributor name, the 17-digit LPG ID or registered mobile, and the user's login. A bank SMS is useful.

## Steps

1. Ask for the gas company, distributor and the last booking date.
2. Open https://mylpg.in/, ask the user to log in with the mobile number and type the OTP. If a captcha or OTP appears, pause and ask the user to type it in the browser or send it in chat for this one use.
3. Open the subsidy or cylinder booking history page and read each booking: date, amount, subsidy status as shown, and the bank account (last four digits).
4. If the page shows no subsidy or a wrong account, explain the usual causes without claiming one: bank not linked or seeded, Aadhaar not seeded, or no subsidy applicable at present. Say to check the page for the current status of the subsidy.
5. Check the payment on https://pfms.nic.in/ or with the bank SMS; offer `in-dbt-status`.
6. To fix the bank link, tell the user to visit the distributor with passbook and Aadhaar, or use the option on MyLPG. If unresolved, offer `in-cpgrams-grievance`. If the site is down, slow or looks different from this description, stop, tell the user, and give the link to retry later; do not guess fields.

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

https://mylpg.in/
https://pfms.nic.in/
https://pgportal.gov.in/
