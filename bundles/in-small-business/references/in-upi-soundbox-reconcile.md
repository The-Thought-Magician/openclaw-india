---
name: in-upi-soundbox-reconcile
description: Match UPI credits from SMS or a bank statement against bills to find missing payments or fake payment claims (UPI, soundbox, QR, reconcile).
homepage: https://www.npci.org.in/what-we-do/upi/product-statistics
metadata:
  {
    "openclaw": { "emoji": "🔊" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["kirana owners", "shopkeepers"],
        "evidence": "https://www.npci.org.in/what-we-do/upi/product-statistics",
        "checked": "2026-12-19",
      },
  }
---

# Reconcile UPI collections

## When to use

- "aaj UPI se kitna aaya, bill se milao"
- "Match my UPI credits with today's bills"
- The user pastes bank SMS texts and a bill list and asks which payment is missing.

## What you need

The bank SMS texts or a statement (PDF, photo or text) and the bill list for the same day or period.
If one is missing, ask for it.

## Steps

1. Read each credit from the SMS or statement: amount, time, sender name or UPI reference if shown.
2. Read each bill: number, time, amount.
3. Match by amount and time. Mark each bill as matched, not found in credits, or matched twice. Mark credits with no bill.
4. For a customer who claims to have paid but no credit shows, say that only the bank credit proves it. A screenshot from the customer or a soundbox voice does not. Suggest the shop owner check the bank app.
5. Give totals: bills, credits, and the difference.
6. If a statement photo is unclear, ask for a clearer one. Do not guess digits.

## Privacy

Do not keep customer names, UPI IDs, phone numbers or account numbers from the texts. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language. First line: total received against total billed, and the difference. Then the unmatched items, one per line.

## Sources

https://www.npci.org.in/what-we-do/upi/product-statistics
