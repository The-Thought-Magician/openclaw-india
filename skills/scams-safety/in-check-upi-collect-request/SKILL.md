---
name: in-check-upi-collect-request
description: Explain if a UPI collect request or QR will send or receive money and warn on receive-money scams (UPI collect, QR scan, PhonePe, GPay)
homepage: https://www.npci.org.in/what-we-do/upi/product-overview
metadata:
  {
    "openclaw": {
      "emoji": "💳"
    },
    "india": {
      "area": "scams-safety",
      "access": "document",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "elders",
        "olx-sellers",
        "shopkeepers"
      ],
      "evidence": "https://ianslive.in/indians-lose-over-rs-52976-crore-to-cyber-frauds-over-six-years-report--20260103154943",
      "checked": "2026-12-19"
    }
  }
---

# Is this UPI request safe

## When to use

- "Buyer ne QR bheja hai paisa aane ke liye, scan karun?"
- "Ye collect request kya hai"
- "Is this UPI request safe to approve?"

## What you need

A screenshot of the request or QR, or the UPI link text (upi://pay...). Ask what the user thinks will happen.

## Steps

1. Read the request. A collect request asks the user to pay: approving it and entering the UPI PIN sends money out.
2. Say the rule: to receive money you never enter a UPI PIN. A request that makes the user enter a PIN is a payment, whatever the buyer says.
3. For a pasted upi://pay link, read its fields per the NPCI UPI specification (payee address, payee name, amount, note) and tell the user who gets the money and how much.
4. For a QR from a buyer, say that scanning it to receive money is not how UPI works. The seller can share their own QR or ID instead.
5. Tell the user to decline the request and not approve it, and not to share a PIN or OTP with anyone.
6. If money already left, tell the user to call their bank through the official number and report quickly; use `in-bank-fraud-dispute-2`.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language. First line: "This will take money out of your account" or "This will bring money in". Then who is paid and how much. End with "Decline it" or the next action.

## Sources

https://www.npci.org.in/what-we-do/upi/product-overview
https://ianslive.in/indians-lose-over-rs-52976-crore-to-cyber-frauds-over-six-years-report--20260103154943
