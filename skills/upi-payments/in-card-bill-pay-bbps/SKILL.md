---
name: in-card-bill-pay-bbps
description: Pay a credit card bill through BBPS in the user's own UPI or bank app, with a clear approval step (card bill pay, BBPS, credit card payment)
homepage: https://www.npci.org.in/what-we-do/bbps/product-overview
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
      "area": "upi-payments",
      "access": "browser_login",
      "languages": [
        "hi"
      ],
      "users": [
        "salaried"
      ],
      "evidence": "https://www.npci.org.in/what-we-do/bbps/product-overview",
      "checked": "2026-12-19"
    }
  }
---

# Pay a credit card bill through BBPS

## When to use

- "Card bill pay karo"
- "Credit card ka bill BBPS se bhar do"
- "Help me pay my credit card bill, minimum due only"

## What you need

The card issuer's name, the amount the user wants to pay (total, minimum or other), and the user's login to their own UPI or bank web portal.
There is no open API, so this runs in the user's own logged-in session.

## Steps

1. Ask the user to open their own bank or UPI web portal in the OpenClaw browser and log in themselves. Ask for the name of the portal if it is unclear.
2. Go to the Bharat BillPay or BBPS section, choose credit card as the category, and pick the card issuer.
3. Ask the user to enter the card number in the field themselves, or confirm the last four digits if the page already shows them. Do not store it.
4. If the page fetches the bill, read the total due, minimum due and due date, and tell the user. If it does not, ask the user for the amount from their statement.
5. Fill only the amount the user chose. Then stop and show them issuer, last four digits, amount and payment source.
6. The user enters their own PIN or OTP. Ask them to complete any captcha.
7. After payment, read the confirmation: transaction reference and amount. If the page is down or the issuer is not listed, say so and point to the issuer's official site or the NPCI BBPS page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the card number, the PIN or any login detail.

## Reply

Reply in the user's language, short.
First line: paid or not paid, amount and reference. Then a reminder that card credit can take a short time to show; check the issuer's page for how long.

## Sources

https://www.npci.org.in/what-we-do/bbps/product-overview
