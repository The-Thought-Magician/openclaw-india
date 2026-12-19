---
name: in-gst-late-fee-calc
description: Work out late fee and interest for delayed GST returns from your dates (GST late fee, interest 18%, GSTR-3B penalty, late filing).
homepage: https://www.cbic.gov.in/
metadata:
  {
    "openclaw": { "emoji": "⏰" },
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

# GST late fee and interest

## When to use

- "3 mahine late GST bhari, penalty kitni"
- "How much late fee for GSTR-3B filed 40 days late?"
- The user sends the document or details for this task in chat.

## What you need

Return type (GSTR-1, GSTR-3B, GSTR-4 and so on), the period, the due date, the actual or planned filing date.
Whether it is a NIL return, the turnover class if the late-fee notification depends on it, and the tax payable.
Ask for any missing date.

## Steps

1. Confirm the due date. Check it on the notifications page of https://www.cbic.gov.in/ or https://www.gst.gov.in/newsandupdates; extensions change it.
2. Count the days late: filing date minus due date.
3. Find the late-fee notification for that return type on https://www.cbic.gov.in/. Read the per-day amount, the cap and the NIL-return rate from it. Do not use a rate from memory or from a blog.
4. Compute late fee = days x per-day amount, up to the cap in the notification. Show the CGST and SGST split.
5. Compute interest on the unpaid tax only: tax x rate x days / 365. The rate is set by notification; the commonly quoted 18% a year must be confirmed on the page.
6. Show the working line by line so a CA can check it. If you cannot confirm a rate, give the formula and ask the user to check the linked notification. This is an explanation of the official process, not tax advice; for a decision, point to the official helpline on the linked page or to a CA.

## Privacy

Never store full PAN, Aadhaar, bank account numbers, passwords or OTPs.
Keep GSTINs only for the current task; show only the last four digits of any PAN or bank account back to the user.

## Reply

First line: total late fee plus interest, with the date it is counted to.
Then the working in short lines and the next action (pay through the GST portal, or ask the CA).

## Sources

https://www.cbic.gov.in/
https://www.gst.gov.in/newsandupdates
