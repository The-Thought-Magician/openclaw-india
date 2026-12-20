---
name: in-cash-ledger
description: Keep a daily khata of cash and UPI sales for a small shop from text or voice notes and give a day total (khata, bikri, kirana, UPI ledger)
homepage: https://www.npci.org.in/
metadata:
  {
    "openclaw": {
      "emoji": "📒"
    },
    "india": {
      "area": "upi-payments",
      "access": "document",
      "languages": [
        "hi"
      ],
      "users": [
        "kirana",
        "shopkeepers"
      ],
      "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
      "checked": "2026-12-19"
    }
  }
---

# Daily cash and UPI khata for a shop

## When to use

- "Aaj ki bikri 5400, UPI 3200"
- "Aaj ka hisab bana do"
- "Record today's sales: cash 2200, UPI 3200, expenses 600"

## What you need

A text or transcribed voice note with the day's sales split by cash and UPI, and any expenses or credit given.
If only a total is given, ask which part was UPI.

## Steps

1. Read the note and pull out: date (assume today if not said), cash sales, UPI sales, expenses, credit given (udhaar) with name, and credit recovered.
2. Cash in hand = cash sales + recovered credit - expenses paid in cash. UPI is held in the bank, so keep it as a separate line. Show the arithmetic.
3. If the user's own number conflicts, for example UPI is more than the total, ask which figure is right instead of guessing.
4. If the user sends a UPI app screenshot or SMS for the day, compare its total with the UPI figure and report any gap.
5. Keep a running list for the week if the user asks, one line per day, in a file in the user's own OpenClaw workspace. Create it only after the user says yes.
6. Offer a weekly total on request. Do not call anything a tax figure; for GST or income-tax questions point to a professional.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Keep only names of udhaar customers the user gave and the figures; no phone numbers or account numbers.

## Reply

Reply in the user's language, short.
First line: day total, split cash and UPI. Then cash in hand and any unpaid udhaar.

## Sources

https://www.npci.org.in/
https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01
