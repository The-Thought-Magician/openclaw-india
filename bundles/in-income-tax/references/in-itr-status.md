---
name: in-itr-status
description: Check whether a filed return is e-verified, processed or defective, and refund status on the income tax portal (ITR status, e-verify, View Filed Returns)
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🔍",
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
      "evidence": "https://www.angelone.in/news/taxation/itr-processing-delays-continue-over-24-lakh-tax-returns-pending-beyond-90-days",
      "checked": "2026-12-19"
    }
  }
---

# ITR processing status

## When to use

- "ITR process hua ya nahi?"
- "Meri return verify hui ki nahi?"
- "What is the status of my ITR for this year?"

## What you need

The user's logged-in browser on the income tax portal and the assessment year. Ask if the user has the acknowledgement number.

## Steps

1. Open https://www.incometax.gov.in/ and ask the user to log in with their own user ID and password.
2. Go to e-File > Income Tax Returns > View Filed Returns, pick the assessment year, and read the status line for the return: filed, e-verified, processed, defective, or refund issued, with dates.
3. If not e-verified, say so first and tell the user the e-verification has a time limit shown on the portal; offer to guide them to e-Verify with Aadhaar OTP or net banking, with the user entering every OTP.
4. If the status is 'defective' or a notice is shown, point to the in-it-notice-explain skill.
5. If processed, read refund or demand and say to look at the intimation for details (in-intimation-143-1 skill).
6. If a captcha or OTP appears, stop and ask the user to enter it. If the portal is down, shows an error, or a page looks different from these steps, tell the user, share the link, and ask them to retry later; do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store the user's portal password, OTP, full PAN, Aadhaar or bank account numbers in memory or files; show only the last four digits back.
Do not save downloaded returns or notices beyond the current task unless the user asks.

## Reply

Answer in the user's language, short.
First line: status and date. Then refund or demand, and the next action if any.

## Sources

https://www.incometax.gov.in/
