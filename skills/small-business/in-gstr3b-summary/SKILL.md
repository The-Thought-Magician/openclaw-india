---
name: in-gstr3b-summary
description: Work out outward tax, ITC and net payable from GSTR-1 and GSTR-2B data so the owner or CA can file GSTR-3B (GSTR-3B, GSTR-2B, ITC, tax payable).
homepage: https://services.gst.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🧮" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["accountants", "traders"],
        "evidence": "https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf",
        "checked": "2026-12-19",
      },
  }
---

# GSTR-3B figure helper

## When to use

- "is mahine ki GST kitni bharni hai"
- "How much GST do I pay this month?"
- The user sends the document or details for this task in chat.

## What you need

The GSTR-1 data and the GSTR-2B for the month, as JSON or Excel downloaded by the user from https://services.gst.gov.in/.
Any ITC reversal, opening balance or blocked credit the user knows about.

## Steps

1. Ask the user to download GSTR-1 and GSTR-2B from the portal and send them. You cannot log in or fetch them.
2. Read outward supplies from GSTR-1: taxable value, IGST, CGST, SGST and cess.
3. Read the ITC available from GSTR-2B. Note the items it marks as not available or reversed.
4. Remove blocked or ineligible credit the user mentions; use `in-gst-itc-eligibility` for any doubtful bill.
5. Compute net payable per head: outward tax minus eligible ITC, applied in the order the portal uses. Show the working.
6. Present the figures in the 3B table layout (3.1, 4, 6.1) for the owner or CA to check. Tell them to file on the portal themselves.
7. If a file looks incomplete or the totals do not match, say so and ask. This is an explanation of the official process, not tax advice; for a decision, point to the official helpline on the linked page or to a CA.

## Privacy

Never store full PAN, Aadhaar, bank account numbers, passwords or OTPs.
Keep GSTINs only for the current task; show only the last four digits of any PAN or bank account back to the user.

## Reply

First line: net tax payable and the total ITC used.
Then the table figures and the items needing a check.

## Sources

https://services.gst.gov.in/
https://www.gst.gov.in/
