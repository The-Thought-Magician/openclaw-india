---
name: in-file-itr2-capgains
description: Build an ITR-2 with capital gains from broker P&L and AIS for shares, mutual funds and property, for your approval (ITR-2, capital gains, Schedule CG).
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📈", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "income-tax",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["investors", "salaried"],
        "evidence": "https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions",
        "checked": "2026-12-19",
      },
  }
---

# File ITR-2 with capital gains

## When to use

- "Shares bechne ka tax kaise bharu?"
- "File ITR-2, I sold shares and mutual funds"
- "Property bechi hai, ITR-2 kaise bharun?"

## What you need

The user at their own computer with the OpenClaw browser enabled, broker P&L or CAS, AIS, Form 16 if salaried, and sale and purchase papers for property. The user types login, OTP and captcha. Work out the gains first with `in-capgains-compute`.

## Steps

1. Read the P&L, CAS and AIS; compute short and long term gains per asset and match them with AIS entries.
2. Open https://www.incometax.gov.in/ in the OpenClaw browser and ask the user to log in.
3. Choose the filing route: the online form, or the offline utility from the Downloads section of https://www.incometax.gov.in/iec/foportal/ (exact path unverified; check the page). Use the one that lets the capital gains schedule be filled; for many trades, the offline JSON route may suit.
4. Fill the capital gains schedule from the computed table, plus salary, other income and deductions from the user's papers. Ask when a figure is missing; never guess.
5. Show the summary and total tax and refund. Submit or upload only after approval, then guide e-verification (`in-everify-help`).
6. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves, or send it in chat for this one use.
7. If the portal is down, shows a maintenance notice, or the page looks different from these steps, tell the user, do not retry in a loop, and point to the linked official help page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Do not keep the user's documents, income figures or login details after the task.

## Reply

Reply in the user's language. First line: ready for review or filed, and the tax due or refund. Then what is left.

## Sources

https://www.incometax.gov.in/
https://www.incometax.gov.in/iec/foportal/
https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions
