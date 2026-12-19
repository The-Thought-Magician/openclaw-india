---
name: in-fake-payment-screenshot
description: Warn that a payment screenshot is not payment and check the bank SMS credit before releasing goods (fake UPI screenshot, payment fraud).
homepage: https://cybercrime.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "⚠️"
    },
    "india": {
      "area": "small-business",
      "access": "document",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "kirana",
        "shopkeepers"
      ],
      "evidence": "https://www.npci.org.in/what-we-do/upi/product-statistics",
      "checked": "2026-12-19"
    }
  }
---

# Spot fake payment screenshots

## When to use

- "customer ne screenshot dikhaya, asli hai?"
- "Is this UPI payment screenshot real?"
- The user forwards a screenshot and the shop's bank SMS and asks if money came.

## What you need

The screenshot and, if possible, the shop's bank SMS or UPI app notification for that time, with the amount and time the customer claims.

## Steps

1. Tell the user first: a screenshot cannot be verified and can be faked; only a credit in the shop's own bank account or app is proof.
2. Read the screenshot: amount, time, UPI reference, receiver name. Note anything odd: wrong receiver name, a time in the future, a pending or failed status.
3. Ask the user to check their own bank SMS or app history for the same amount near that time. If the user sends it, match amount, time and sender.
4. If no credit is there, advise: do not hand over goods; ask the customer to pay again or wait for the credit, and show the customer the shop's own QR.
5. Never click a link or approve a "collect request" the customer sends; a collect request takes money out. Never share a UPI PIN or OTP.
6. If the user was cheated, point to their bank and to the National Cybercrime Reporting Portal https://cybercrime.gov.in/ and say to check that page for the current reporting steps.

## Privacy

Do not keep the user's identity or business papers after the task.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: "Not proof of payment until your bank shows the credit", then what matched or did not match and the next action.

## Sources

https://www.npci.org.in/what-we-do/upi/product-statistics
https://cybercrime.gov.in/
