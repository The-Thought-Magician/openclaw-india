---
name: in-file-itr1-salaried
description: Prepare an ITR-1 for a salaried person from Form 16, AIS and deductions on the portal, for your approval before submit (file ITR, ITR-1, Form 16).
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📝", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "income-tax",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["first-time-filers", "salaried"],
        "evidence": "https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions",
        "checked": "2026-12-19",
      },
  }
---

# File ITR-1 for salaried

## When to use

- "Meri ITR file kar do"
- "File my ITR-1"
- "Pehli baar ITR bharni hai, madad karo"

## What you need

The user at their own computer with the OpenClaw browser enabled, Form 16, AIS, bank account details for the refund, deduction proofs, and the regime choice. The user types the login, OTP and captcha. First check `in-filing-needed` and that ITR-1 fits (see the form's eligibility on the portal).

## Steps

1. Read Form 16 and the AIS; list salary, TDS, interest and other income and note any gap between them (`in-form16-vs-ais`).
2. Open https://www.incometax.gov.in/ in the OpenClaw browser and ask the user to log in.
3. Start the online ITR-1 filing for the right year and pick the regime and the filing status the user confirms. Let pre-filled data load and compare it with the documents.
4. Fill only values from the user's documents: income, deductions, taxes paid, bank account for refund. Ask when a figure is missing; never guess.
5. Show a summary: total income, deductions, tax payable or refund. Fix anything the user disputes.
6. Submit only after approval. Then tell the user to e-verify at once (`in-everify-help`).
7. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves, or send it in chat for this one use.
8. If the portal is down, shows a maintenance notice, or the page looks different from these steps, tell the user, do not retry in a loop, and point to the linked official help page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Do not keep the user's documents, income figures or login details after the task.

## Reply

Reply in the user's language. First line: ready for review or filed, and the refund or tax due. Then what is left, e-verification first.

## Sources

https://www.incometax.gov.in/
https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions
