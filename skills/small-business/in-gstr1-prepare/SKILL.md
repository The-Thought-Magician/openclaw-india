---
name: in-gstr1-prepare
description: Turn sales bills or a Tally or Excel export into a GSTR-1 summary and JSON for review before you upload it (GSTR-1, sales return, offline tool).
homepage: https://www.gst.gov.in/download/returns
metadata:
  {
    "openclaw": { "emoji": "📊" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["small manufacturers", "traders"],
        "evidence": "https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Prepare GSTR-1 from sales

## When to use

- "meri sales ki file se GSTR-1 banao"
- "Make my GSTR-1 from this sales file"
- The user sends the document or details for this task in chat.

## What you need

The sales bills as a file or photos: Tally, Excel, CSV or PDF.
The period, the user's GSTIN and state.

## Steps

1. Ask the period and the file. Read every sale: date, invoice number, buyer GSTIN (if any), place of supply, taxable value, rate and tax.
2. Open https://www.gst.gov.in/download/returns and read the GSTR-1 offline tool page and its JSON schema notes. Match the table layout (B2B, B2C, credit notes, HSN summary) to those.
3. Sort sales into the right tables and total taxable value and tax for each. Flag missing buyer GSTIN, missing HSN or duplicate invoice numbers.
4. Produce a review summary table and the JSON or Excel file in the layout from that page.
5. Show the totals and every flagged line. The user or CA must check them before uploading.
6. Tell the user to upload the file themselves on the GST portal. You do not log in or file. If the schema page has changed, say so and give the link. This is an explanation of the official process, not tax advice; for a decision, point to the official helpline on the linked page or to a CA.

## Privacy

Never store full PAN, Aadhaar, bank account numbers, passwords or OTPs.
Keep GSTINs only for the current task; show only the last four digits of any PAN or bank account back to the user.

## Reply

First line: number of invoices and total tax for the period, and how many lines are flagged.
Then the flagged lines and where the file is.

## Sources

https://www.gst.gov.in/download/returns
https://www.gst.gov.in/
