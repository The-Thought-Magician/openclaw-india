---
name: in-refund-bank-fix
description: Fix the bank account for an income tax refund: pre-validate and nominate the right account on the portal (refund galat account, bank validate, nominate)
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🏦", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "income-tax",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "salaried", "women"],
        "evidence": "https://www.businesstoday.in/amp/personal-finance/tax/story/why-your-income-tax-refund-isnt-credited-even-after-5-months-what-you-can-do-about-it-510571-2026-01-12",
        "checked": "2026-12-19",
      },
  }
---

# Fix the bank account for the refund

## When to use

- "Refund galat account me gaya"
- "How do I change the bank account for my ITR refund?"
- "Mera bank account refund ke liye validate kaise hoga?"

## What you need

The user's own login on the portal and the bank account they want the refund in (the last four digits are enough to identify it).
Ask which bank account they want; do not guess.

## Steps

1. Ask the user to open https://www.incometax.gov.in/ and sign in. The user logs in to the portal themselves in the OpenClaw browser. Do not read or keep their password. The user types any OTP or captcha.
2. Open Profile > My Bank Account. List the accounts shown with only the last four digits and their validation status.
3. If the wanted account is missing, guide the user to add it. If it is there but not validated or not nominated for refund, guide them to validate it and nominate it for refund. Follow the labels the portal shows.
4. The portal may send an OTP to the registered mobile or email. The user enters it. Never ask for card PIN or net-banking password.
5. Show the final choice and wait for yes before saving (see Approval). Read out the saved status.
6. Explain that the refund goes to the nominated validated account. If a refund already failed, offer `in-refund-failed`.
7. If the portal is down or shows a maintenance message, say so, and ask the user to try again later. If a page looks different from these steps, describe what you see and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not note full account numbers or IFSC beyond this chat.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: which account is nominated and whether it is validated. Then the next action.

## Sources

https://www.incometax.gov.in/
https://www.businesstoday.in/amp/personal-finance/tax/story/why-your-income-tax-refund-isnt-credited-even-after-5-months-what-you-can-do-about-it-510571-2026-01-12
