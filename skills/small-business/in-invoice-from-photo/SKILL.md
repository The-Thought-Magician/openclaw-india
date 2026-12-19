---
name: in-invoice-from-photo
description: Read a photo of a handwritten bill and turn it into a clean invoice and ledger entry (parchi to invoice, bill photo, kirana, khata).
homepage: https://khatabook.com/ta/about/
metadata:
  {
    "openclaw": { "emoji": "📷" },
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

# Digitise a paper bill

## When to use

- "is parchi ko invoice me badlo"
- "Convert this handwritten bill into an invoice"
- The user sends the document or details for this task in chat.

## What you need

A clear photo of the paper bill, taken flat and in good light.
The seller's and buyer's names, and the GSTIN if a tax invoice is wanted.

## Steps

1. Read the photo with local OCR. List every line: item, quantity, price, line total and the bill total.
2. Check the arithmetic. If a line total or the grand total does not match, show the mismatch and ask the user which is correct.
3. If a word or number is unclear, quote it and ask; never guess an amount.
4. Make a clean invoice with the same items and a date. Ask for the buyer name and invoice number if the paper bill has none.
5. If tax is needed, ask the rate for each item; use `in-invoice-create` for a full GST invoice.
6. Offer to add the amount to the buyer's khata with `in-khata-add-entry`, only if the user says yes.

## Privacy

Do not store customer phone numbers or addresses beyond what the task needs.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

First line: items read and the total.
Then the clean invoice and any line you were unsure of.

## Sources

https://khatabook.com/ta/about/
