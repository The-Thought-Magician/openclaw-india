---
name: in-daily-sales-summary
description: Give the day's sales, expenses, cash and UPI totals and profit from what the shopkeeper tells you (daily hisaab, khata, cash book, aaj ka profit).
homepage: https://khatabook.com/ta/about/
metadata:
  {
    "openclaw": {
      "emoji": "📒"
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
      "evidence": "https://khatabook.com/ta/about/",
      "checked": "2026-12-19"
    }
  }
---

# End-of-day cash and sales summary

## When to use

- "aaj ka hisaab batao"
- "Today's profit?"
- "Cash 4200, UPI 6800, kharcha 1500 - kitna bacha?"

## What you need

The day's entries, spoken or typed: cash sales, UPI sales, credit (udhaar) sales, expenses and opening cash. Ask for the missing ones. This skill keeps no ledger of its own beyond what the user sends in this chat.

## Steps

1. Collect the entries and repeat them back as a short list for the user to confirm.
2. Add up: total sales = cash + UPI + udhaar; cash in hand = opening cash + cash sales - cash expenses; UPI to bank = UPI sales; money to collect = udhaar given today.
3. Subtract expenses to get the day's profit. Say clearly that this is sales minus listed expenses and does not include stock cost unless the user gave it.
4. If the user also gives yesterday's figures, show the difference.
5. If any number looks odd (negative cash, expense larger than sales), ask before finalising.
6. Offer to paste the summary into a sheet or send it as a message the user can keep.

## Privacy

Do not keep the user's identity or business papers after the task.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: total sales and profit. Then cash, UPI and udhaar on separate lines, then any item to check.

## Sources

https://khatabook.com/ta/about/
