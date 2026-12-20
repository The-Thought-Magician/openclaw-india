---
name: in-export-invoice-lut
description: Prepare an export invoice and help file a GST LUT for exports without IGST payment (LUT, export invoice, zero rated, bond).
homepage: https://services.gst.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🌍",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "small-business",
      "access": "browser_login",
      "languages": [
        "en",
        "hi"
      ],
      "users": [
        "artisans",
        "exporters"
      ],
      "evidence": "https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf",
      "checked": "2026-12-19"
    }
  }
---

# Export invoice and LUT

## When to use

- "export ke liye LUT kaise bharte hain"
- "Help me file LUT for this financial year"
- The user sends an export order and asks what to put on the invoice.

## What you need

GSTIN and GST portal login, the financial year, the authorised signatory details, and for the invoice: buyer name and country, goods, HSN code, value, currency and terms. Ask the user to log in themselves.

## Steps

1. For the invoice: draft with your name, address and GSTIN, invoice number and date, buyer and country, goods with HSN, quantity, value and currency, and a line stating supply is under LUT without payment of IGST. Check the exact wording with the user's accountant or the CBIC pages.
2. To file LUT, open https://services.gst.gov.in/ in the OpenClaw browser and let the user log in. Stop at any captcha or OTP and ask the user to type it.
3. Go to Services > User Services > Furnish LUT, choose the financial year and read the form fields.
4. Fill only values the user confirmed; the form asks for signatory details and a declaration. Show them to the user.
5. Signing needs the user's own DSC or EVC, which they must complete themselves.
6. If the page is down or changed, give https://services.gst.gov.in/ and say to retry later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's identity or business papers after the task.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: what was prepared or filed and the ARN if given. Then the next action.

## Sources

https://services.gst.gov.in/
