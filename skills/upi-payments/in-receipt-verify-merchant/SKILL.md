---
name: in-receipt-verify-merchant
description: Check a customer's UPI payment screenshot for signs of a fake or edited one and tell the shop to confirm in its own app (fake screenshot, soundbox, UTR)
metadata:
  {
    "openclaw": { "emoji": "🔍" },
    "india":
      {
        "area": "upi-payments",
        "access": "document",
        "languages": ["hi"],
        "users": ["shopkeepers", "street vendors"],
        "evidence": "https://www.freepressjournal.in/tech/india-reports-805-crore-upi-fraud-till-nov-fy26-amid-rising-digital-payments",
        "checked": "2026-12-19",
      },
  }
---

# Is this payment screenshot genuine?

## When to use

- "customer ne screenshot dikhaya, asli hai?"
- "Is this payment screenshot fake?"
- "Screenshot edit toh nahi hai, kaise pata chale?"

## What you need

The screenshot the customer showed, as an image, and the amount and time the shop expected.

## Steps

1. Read: amount, time, payee name, UTR, status and the app look.
2. Check for signs: UTR missing or of odd length, text that is misaligned or in mixed fonts, time that does not match now, payee name that is not the shop's, status other than success.
3. Say clearly that this check is a guess from the image. The only sure proof is the credit in the shop's own merchant app, soundbox or bank SMS.
4. Tell the shop to open its own app or bank SMS and look for the same amount and UTR before handing over goods.
5. If the customer pressures the shop, tell the shop to wait for the credit message.

## Privacy

Do not keep full account, card, Aadhaar or PAN numbers, UPI IDs or phone numbers from what the user sends; show only the last four digits back.

## Reply

Reply in the user's language. First line: signs found or not, and the words "confirm in your own app". Then the checks.

## Sources

https://www.freepressjournal.in/tech/india-reports-805-crore-upi-fraud-till-nov-fy26-amid-rising-digital-payments
