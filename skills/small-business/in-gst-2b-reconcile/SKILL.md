---
name: in-gst-2b-reconcile
description: Match purchase bills with GSTR-2B and list missing invoices so input tax credit is not lost (GSTR-2B, ITC, reconcile, supplier bill).
homepage: https://services.gst.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🔍"
    },
    "india": {
      "area": "small-business",
      "access": "document",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "accountants",
        "traders"
      ],
      "evidence": "https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf",
      "checked": "2026-12-19"
    }
  }
---

# Reconcile purchases with GSTR-2B

## When to use

- "supplier ne bill upload nahi kiya, ITC kaise check karun"
- "Reconcile my purchase register with GSTR-2B"
- The user sends the GSTR-2B Excel or JSON and a purchase register.

## What you need

GSTR-2B downloaded from https://services.gst.gov.in/ as Excel or JSON, and the purchase register or bills for the same month. Ask for the month and GSTIN.

## Steps

1. Confirm both files are for the same month and GSTIN.
2. Match each purchase line to a GSTR-2B line by supplier GSTIN, invoice number and date, then check taxable value and tax amounts.
3. Make four lists: matched, in books but not in 2B, in 2B but not in books, and mismatched amounts or numbers.
4. For "not in 2B", say the likely reason (supplier has not filed or has not uploaded) and suggest asking the supplier to file; show the tax amount at risk.
5. Do not tell the user to claim or reverse credit as a final decision; explain what the GST pages say and point to the accountant.
6. If a file is unreadable or the format has changed, say so and ask for the Excel version.

## Privacy

Do not keep the user's identity or business papers after the task.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: matched count and the total tax at risk. Then the lists, biggest amount first, and the next action.

## Sources

https://services.gst.gov.in/
https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf
