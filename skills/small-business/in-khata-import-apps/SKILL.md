---
name: in-khata-import-apps
description: Import your ledger export (CSV, Excel or PDF) from Khatabook, OkCredit or another khata app into this assistant (khata import, Khatabook, OkCredit).
homepage: https://khatabook.com/ta/about/
metadata:
  {
    "openclaw": { "emoji": "📥" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["kirana owners", "shopkeepers"],
        "evidence": "https://khatabook.com/ta/about/",
        "checked": "2026-12-19",
      },
  }
---

# Import a khata from another app

## When to use

- "Khatabook ka data yahan laao"
- "Import my OkCredit ledger"
- The user sends the document or details for this task in chat.

## What you need

The report exported from the app as PDF or Excel. The user exports it from within their own app; this skill cannot log in.
The app name and the period covered.

## Steps

1. Ask which app and ask the user to export the customer report or ledger from the app's own report option. The apps document PDF and Excel reports; if the user cannot find it, point them to the app's help page.
2. Read the file. Find the columns: customer, date, amount, credit or payment, running balance.
3. Show the first five rows as parsed and ask the user to confirm the columns before the whole import.
4. Check totals. Compare the sum per customer with the balance in the export and flag any difference.
5. Import into the local ledger only after a yes. Skip an entry that already exists with the same customer, date and amount, and tell the user how many were skipped.
6. If the file is a scanned image or the layout is odd, say what you could not read and ask for a clearer export.

## Privacy

Do not store customer phone numbers or addresses beyond what the task needs.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

First line: number of customers and entries imported, and the total outstanding.
Then any rows skipped or mismatched.

## Sources

https://khatabook.com/ta/about/
