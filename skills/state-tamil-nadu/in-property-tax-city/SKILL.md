---
name: in-property-tax-city
description: Check urban property tax dues and assessee history on the Tamil Nadu urban e-pay portal (property tax, veri, assessment no, TN urban).
homepage: https://tnurbanepay.tn.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🏠",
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
        "homeowners"
      ],
      "evidence": "https://tnurbanepay.tn.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# Property tax payment info

## When to use

- "Property tax evlo pending?"
- "எனது சொத்து வரி எவ்வளவு நிலுவை?"
- "Mera Chennai property tax kitna baaki hai?"

## What you need

The user's urban local body (corporation or municipality), the assessment or property tax number from an old receipt, and the user's own login on the portal. Ask for any that is missing.

## Steps

1. Open https://tnurbanepay.tn.gov.in in the OpenClaw browser.
2. Ask the user to log in on the login form themselves. If they have no login, look for the no-login links on the home page, such as Assessee History.
3. Choose the user's local body and enter the assessment number. Read the owner name, half-year, demand, amount paid and balance due.
4. The home page does not name property tax payment clearly. If you cannot find a pay or dues option, say so and ask the user to check the portal or their local body office.
5. Never pay yourself. Tell the user the due amount and let them pay on the portal.
6. If the site is down, shows an error page or a 502/503, stop, say the portal is unavailable, and ask the user to try later; do not retry in a loop.
7. If a captcha or OTP appears, ask the user to type it in the browser themselves; never guess it or bypass it.
8. If the page looks different from these steps or the menu item is missing, say so and point the user to the official page in Sources instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep passwords, OTPs or login details after the task.

## Reply

Amount due and period first, then the next step.
Reply in the user's language, short, with the key fact first.

## Sources

https://tnurbanepay.tn.gov.in/
