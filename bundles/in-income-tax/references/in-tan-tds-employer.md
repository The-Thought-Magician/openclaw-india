---
name: in-tan-tds-employer
description: Explain TAN, quarterly TDS returns (24Q, 26Q) and due dates for a small employer or shopkeeper, and guide the TAN and TRACES steps (TAN, TDS return, Form 24Q)
homepage: https://www.onlineservices.tin.nsdl.com/TAN/
metadata:
  {
    "openclaw": { "emoji": "🧾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "income-tax",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["shopkeepers", "small-employers"],
        "evidence": "https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions",
        "checked": "2026-12-19",
      },
  }
---

# TAN and TDS returns for an employer

## When to use

- "Naukar ki salary pe TDS?"
- "Do I need a TAN to deduct TDS on salary I pay?"
- "24Q aur 26Q kya hain, kab bharna hai?"

## What you need

What the user pays (salary, contractor fees, rent), the monthly amounts, whether they already have a TAN.
For TRACES steps: the user's own login.

## Steps

1. Ask what payments the user makes. Salary above the tax threshold falls under Form 24Q; other payments to residents under Form 26Q. Say that the user should confirm the section and rate for each payment with `in-tds-rate-lookup`.
2. TAN: if the user has none, send them to the TAN application at https://www.onlineservices.tin.nsdl.com/TAN/ and list what to keep ready (PAN, address, contact). Do not fill it for them unless asked; if asked, follow the Approval section.
3. Explain the cycle: deduct TDS when paying, deposit it with the government by the due date, file the quarterly return, then issue TDS certificates. Read the current due dates and late-fee rules from the official pages, not from memory.
4. Return filing and corrections: TRACES at https://traces.tdscpc.gov.in/ . The user signs in themselves. The user types any captcha or OTP themselves.
5. If the user is unsure whether TDS applies at all, say to check the linked official pages or ask a chartered accountant.
6. If the portal is down or shows a maintenance message, say so, and ask the user to try again later. If a page looks different from these steps, describe what you see and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep TAN login details or employee salary lists beyond this chat.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: which form and what is due, per the official page. Then the next action.

## Sources

https://www.onlineservices.tin.nsdl.com/TAN/
https://traces.tdscpc.gov.in/
https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions
