---
name: in-invoice-numbering-check
description: Check an invoice for missing GSTIN, HSN, place of supply or series errors against CGST Rule 46 (invoice check, GST invoice format).
homepage: https://www.cbic.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🔢" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["freelancers", "traders"],
        "evidence": "https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Invoice compliance check

## When to use

- "meri invoice theek hai kya"
- "Is my invoice correct?"
- The user sends the document or details for this task in chat.

## What you need

The invoice as a PDF or photo; if possible, the previous and next invoice numbers to check the series.

## Steps

1. Read the invoice and list every field found.
2. Open https://www.cbic.gov.in/ and read CGST Rule 46 for a tax invoice. Check each mandatory field: seller name, address and GSTIN, number, date, buyer details when needed, HSN, description, quantity, value, rate, tax, place of supply, signature.
3. Check the number: it must be unique, in a running series and within the length and character limits the rule gives.
4. Check the tax split: CGST and SGST for the same state, IGST for interstate. Check arithmetic of totals.
5. List each problem as missing, wrong or unclear, with the rule it relates to.
6. If you cannot confirm a rule on the page, say so. This is an explanation of the official process, not tax advice; for a decision, point to the official helpline on the linked page or to a CA.

## Privacy

Never store full PAN, Aadhaar, bank account numbers, passwords or OTPs.
Keep GSTINs only for the current task; show only the last four digits of any PAN or bank account back to the user.

## Reply

First line: looks complete or N problems found.
Then each problem in one line with how to fix it.

## Sources

https://www.cbic.gov.in/
https://www.gst.gov.in/
