---
name: in-ais-feedback
description: Spot a wrong or duplicate AIS entry and give feedback on the income tax portal with your approval (AIS feedback, not mine, duplicate, wrong amount).
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": { "emoji": "✍️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "income-tax",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "investors", "salaried"],
        "evidence": "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ais-annual-information-statement",
        "checked": "2026-12-19",
      },
  }
---

# Fix a wrong AIS entry

## When to use

- "AIS me ek entry meri nahi hai, kya karu?"
- "One dividend is shown twice in my AIS"
- "AIS amount galat hai, feedback dena hai"

## What you need

The user at their own computer with the OpenClaw browser enabled, the AIS entry (source name, amount, category) and what is wrong. The user types the login, OTP and captcha. If they only sent a file, read it first and agree on the entry.

## Steps

1. Confirm which entry is wrong and why: not the user's, duplicate, or wrong amount. Check it against a bank statement or certificate the user has.
2. Open https://www.incometax.gov.in/iec/foportal/ in the OpenClaw browser and ask the user to log in.
3. Go to the AIS page as described on the official help page, select the year, open the category and the entry.
4. Choose the feedback option that fits (the portal lists options such as incorrect, duplicate or not the user's). If it asks for the correct amount or a reason, use only what the user confirms.
5. Show the user the exact feedback text before submitting. Submit only after approval, then read back the acknowledgement or status shown.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves, or send it in chat for this one use.
7. If the portal is down, shows a maintenance notice, or the page looks different from these steps, tell the user, do not retry in a loop, and point to the linked official help page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Do not keep the user's documents, income figures or login details after the task.

## Reply

Reply in the user's language. First line: feedback submitted or not, and for which entry. Then what status to expect and the next action.

## Sources

https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ais-annual-information-statement
https://www.incometax.gov.in/
