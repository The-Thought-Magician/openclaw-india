---
name: in-income-proof-loan
description: Collect income proof for a loan or visa from the tax portal: ITR-V, computation, 26AS, AIS (ITR copy, income proof, visa, bank loan)
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🏦",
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
        "salaried",
        "students"
      ],
      "evidence": "https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions",
      "checked": "2026-12-19"
    }
  }
---

# Income proof for loan or visa

## When to use

- "Visa ke liye ITR copy"
- "Visa ke liye ITR copy chahiye"
- "Bank ko income proof dena hai, kya kya lagega?"
- "I need my last 3 years ITR for a loan"

## What you need

The user's logged-in browser on the income tax portal, which years are needed, and the lender's or embassy's written list of documents. Ask for the list if the user has it.

## Steps

1. Ask the user what the bank or embassy asked for and for how many years; do not assume.
2. Open https://www.incometax.gov.in/ and let the user log in on their own.
3. Open e-File > Income Tax Returns > View Filed Returns, choose the assessment year, and download the acknowledgement or ITR-V and the filed return (PDF or JSON) if the user wants them. Where the computation of income is available on the page, download that too.
4. For tax paid and TDS proof, point to Form 26AS and AIS under the portal's e-File > Income Tax Returns or Services menus; menu names can change, so use the on-screen search if you cannot find them.
5. Tell the user that some banks and embassies also want salary slips, Form 16, bank statements or a Chartered Accountant certificate; follow their list.
6. If a return is not shown, it may not be filed or processed yet; say so and do not guess.
7. If a captcha or OTP appears, stop and ask the user to enter it. If the portal is down, shows an error, or a page looks different from these steps, tell the user, share the link, and ask them to retry later; do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store the user's portal password, OTP, full PAN, Aadhaar or bank account numbers in memory or files; show only the last four digits back.
Do not save downloaded returns or notices beyond the current task unless the user asks.

## Reply

Answer in the user's language, short.
First line: which files you downloaded for which years. Then what is still missing against the lender's list.

## Sources

https://www.incometax.gov.in/
