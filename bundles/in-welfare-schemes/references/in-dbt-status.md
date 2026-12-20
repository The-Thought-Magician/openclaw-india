---
name: in-dbt-status
description: Check whether a scheme DBT payment reached your account using bank SMS and PFMS (DBT status, PFMS, sarkari paisa, subsidy, Aadhaar seeding).
homepage: https://pfms.nic.in/
metadata:
  {
    "openclaw": {
      "emoji": "💸"
    },
    "india": {
      "area": "welfare-schemes",
      "access": "document",
      "languages": [
        "hi"
      ],
      "users": [
        "all beneficiaries"
      ],
      "evidence": "https://pgportal.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# Did my DBT payment arrive

## When to use

- "Sarkari paisa account me aaya?"
- "Did my PM-Kisan or scholarship money come? Here is my bank SMS"

## What you need

The scheme name, expected month, and the bank SMS or passbook entry as text or photo. For the portal check, the user's own login.

## Steps

1. Ask which scheme and which month the money is expected.
2. Read the SMS or passbook lines the user sends: date, amount, sender or narration, and the last four digits of the account. Say whether any credit matches the scheme.
3. If nothing matches, point to https://pfms.nic.in/ where the user can look up payment status after logging in; the user types any OTP or captcha.
4. Explain the usual causes without claiming which applies: Aadhaar not seeded or mapped for DBT in the bank, name mismatch, wrong account, or payment not yet released. Say NPCI Aadhaar seeding status is checked through the bank.
5. Suggest the next step: visit the bank branch to confirm seeding, or the `in-aadhaar-update-for-schemes` skill for a name mismatch, or `in-cpgrams-grievance` if the scheme office does not respond.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, captcha text, login details or copies of documents after the task.

## Reply

Answer in the user's language, short.
First line: the key fact (status, eligibility, or what to do first).
Then the next action and the official link. Say plainly when the user must check the official page or visit an office.

## Sources

https://pfms.nic.in/
https://pgportal.gov.in/
