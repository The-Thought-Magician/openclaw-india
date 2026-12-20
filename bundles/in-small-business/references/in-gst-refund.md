---
name: in-gst-refund
description: Check eligibility and prepare the RFD-01 GST refund application for exports, inverted duty or excess payment (GST refund, RFD-01).
homepage: https://services.gst.gov.in/
metadata:
  {
    "openclaw": { "emoji": "💸", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "small-business",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["exporters", "manufacturers"],
        "evidence": "https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf",
        "checked": "2026-12-19",
      },
  }
---

# GST refund application help

## When to use

- "export ka GST refund kaise le"
- "How do I claim a GST refund on exports?"
- The user sends the document or details for this task in chat.

## What you need

The GSTIN, the refund reason (export, inverted duty, excess payment and so on), the period and the supporting documents.
The user logged in to https://services.gst.gov.in/ in the OpenClaw browser.

## Steps

1. Ask for the refund reason and period. On the portal help pages at https://tutorial.gst.gov.in/ read the document list and conditions for that refund type.
2. Compare the user's documents with that list and name each missing item.
3. Open https://services.gst.gov.in/ in the OpenClaw browser. If not logged in, ask the user to log in and type the captcha and OTP themselves.
4. Go to Refunds, then Application for Refund. Select the refund type and period and fill only the values the user has confirmed.
5. Show a summary of the filled application and attached files. Stop before any submit or sign step.
6. If the page is down, has changed or rejects a value, say so and show the message. Do not retry with guessed data. This is an explanation of the official process, not tax advice; for a decision, point to the official helpline on the linked page or to a CA.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full PAN, Aadhaar, bank account numbers, passwords or OTPs.
Keep GSTINs only for the current task; show only the last four digits of any PAN or bank account back to the user.

## Reply

First line: eligible, not eligible or unclear, and the missing documents.
Then the filled details and the one next action.

## Sources

https://services.gst.gov.in/
https://tutorial.gst.gov.in/
