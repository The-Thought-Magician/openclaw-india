---
name: in-pmfby-claim-status-2
description: Check PMFBY crop insurance claim and policy status from the policy number on the pmfby.gov.in farmer corner (fasal bima, claim, kharif, rabi).
homepage: https://pmfby.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🌾",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "local-environment",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "farmers"
      ],
      "evidence": "https://pmfby.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# Crop insurance claim status

## When to use

- "meri fasal bima ka paisa kab aayega"
- "Check my PMFBY claim status for policy number 12345"
- "Fasal bima claim ka status batao"

## What you need

The policy or application number, the season (kharif or rabi) and year, and the state. The user may need to enter a captcha or mobile OTP themselves.

## Steps

1. Open https://pmfby.gov.in/ in the browser and go to the farmer corner status page. Look for the policy or claim status option on that page.
2. Choose the season and year, then enter the policy or application number as the user gave it.
3. If a captcha is shown, ask the user to type it; if an OTP is asked, ask the user to enter it. Do not guess either.
4. Read: status text, insured crop, claim reported date, claim amount if shown, and the payment status.
5. If the page shows no record, ask the user to recheck the number, season and year. If the site is down or the layout changed, say so and ask the user to try later or contact their bank or insurance company as listed on the site.
6. If the claim is pending, tell them to check the official page for the claim steps and not to rely on unofficial agents. Do not state a payment date unless the page shows one.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep names, phone numbers, addresses or exact location after the task.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language, simply. First line: status (for example claim paid, pending, rejected) and amount if shown. Then the next step.

## Sources

https://pmfby.gov.in/
