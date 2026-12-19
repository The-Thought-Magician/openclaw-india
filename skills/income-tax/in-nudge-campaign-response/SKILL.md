---
name: in-nudge-campaign-response
description: Explain a tax department NUDGE or e-campaign SMS or email about mismatched income, check it is genuine, and decide on a revised return (NUDGE, AIS mismatch)
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "📣",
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
        "elders",
        "investors",
        "salaried"
      ],
      "evidence": "https://www.angelone.in/news/taxation/itr-processing-delays-continue-over-24-lakh-tax-returns-pending-beyond-90-days",
      "checked": "2026-12-19"
    }
  }
---

# Respond to a tax department NUDGE/e-campaign message

## When to use

- "Income tax ka message aaya ki ITR revise karo, kya karun?"
- "Got NUDGE mail about foreign assets/capital gains mismatch"
- "Got NUDGE mail about foreign assets or capital gains mismatch"
- "Yeh SMS asli hai ya fake?"

## What you need

The SMS or email text, and the user's logged-in browser on the income tax portal. Ask for the full text and the sender.

## Steps

1. First check if the message is fake: it should not ask for a card, UPI PIN or a link to pay; the user should never click a link in it. Run the in-fake-notice-check skill if installed.
2. Read what it says: the year, the type of mismatch (for example foreign assets, capital gains, deductions), and any suggested action.
3. Open https://www.incometax.gov.in/ , ask the user to log in, and look in Compliance Portal or Pending Actions for the same message; a genuine campaign appears there.
4. Open the details shown and explain the mismatch in plain words, comparing with the user's return and AIS.
5. Explain the options: if the item is already correct, record the response on the portal; if the return is wrong, a revised return (if still allowed) or an updated return, which may carry extra tax; check the dates and cost on the portal.
6. Draft the response or revised figures and show them. The user submits it, with your help only after approval.
7. If a captcha or OTP appears, stop and ask the user to enter it. If the portal is down, shows an error, or a page looks different from these steps, tell the user, share the link, and ask them to retry later; do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store the user's portal password, OTP, full PAN, Aadhaar or bank account numbers in memory or files; show only the last four digits back.
Do not save downloaded returns or notices beyond the current task unless the user asks.

## Reply

Answer in the user's language, short.
First line: genuine or not, and what the message is about. Then the options and which one fits.

## Sources

https://www.incometax.gov.in/
