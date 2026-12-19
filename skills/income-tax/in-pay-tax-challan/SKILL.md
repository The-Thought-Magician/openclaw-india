---
name: in-pay-tax-challan
description: Prepare an advance tax or self-assessment tax challan on e-Pay Tax and walk to payment after your approval (challan 280, self assessment tax, advance tax)
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "💳",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "income-tax",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "freelancers",
        "salaried"
      ],
      "evidence": "https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions",
      "checked": "2026-12-19"
    }
  }
---

# Pay tax by challan

## When to use

- "Self assessment tax kaise bharu?"
- "Advance tax ka challan banao"
- "How do I pay the tax due before filing my ITR?"

## What you need

The PAN, the assessment year or tax year, type of payment (advance tax or self-assessment), the amount, and the user's browser and own bank access. Ask for the amount and where it came from.

## Steps

1. Confirm the amount and the type with the user. Use the in-job-change-form16 or ITR computation if a figure is needed; do not invent the amount.
2. Open https://www.incometax.gov.in/ and go to e-Pay Tax (before login it needs the PAN and a mobile OTP; ask the user to type the OTP).
3. Select the assessment year or tax year and the type: advance tax or self-assessment tax; split the amount into tax, interest and fee only as the user states or the computation shows.
4. Choose the payment mode the user prefers and generate the challan; stop at the page that shows the amount and the mode.
5. Show the challan details to the user and wait for approval before going to the bank page.
6. The user pays on the bank's own page and enters every OTP and PIN; you never do.
7. Afterwards, download the challan receipt (CIN) and tell the user it will appear in 26AS after some days. If the portal is down, shows an error, or a page looks different from these steps, tell the user, share the link, and ask them to retry later; do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store the user's portal password, OTP, full PAN, Aadhaar or bank account numbers in memory or files; show only the last four digits back.
Do not save downloaded returns or notices beyond the current task unless the user asks.

## Reply

Answer in the user's language, short.
First line: amount and type of payment, and the status. Then the challan number or the next action.

## Sources

https://www.incometax.gov.in/
