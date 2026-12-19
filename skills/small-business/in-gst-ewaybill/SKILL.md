---
name: in-gst-ewaybill
description: Prepare an e-way bill from an invoice and vehicle details and stop before generating (e-way bill, EWB, GST transport, maal bhejna).
homepage: https://ewaybillgst.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🚚", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "small-business",
        "access": "browser_login",
        "languages": ["hi", "en", "gu"],
        "users": ["traders", "transporters"],
        "evidence": "https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Generate an e-way bill

## When to use

- "maal bhejna hai, e-way bill banao"
- "I need an e-way bill for this invoice and truck"
- The user sends the document or details for this task in chat.

## What you need

The invoice (PDF or photo) with GSTINs, HSN, taxable value and tax amount.
Transport mode and vehicle number, or the transporter's ID, and the distance.
The user must be logged in to the e-way bill portal in the OpenClaw browser. Ask for any missing field; do not guess.

## Steps

1. Read the invoice and list: supplier and recipient GSTIN, document number and date, HSN, value, tax, and from/to places with PIN codes.
2. Open https://ewaybillgst.gov.in/ in the OpenClaw browser. If the user is not logged in, ask them to log in themselves and enter any captcha or OTP.
3. Go to the generate-new e-way bill page. Fill the form from the invoice and the vehicle or transporter details. Do not change a value the user did not confirm.
4. If the page asks for a field you cannot find on the invoice (for example transaction type or distance), ask the user.
5. Show the full filled form in chat, then stop. Generate only after the user says yes.
6. If the portal is down, shows an error or the form has changed, stop, tell the user, and link the portal so they can retry later. Do not use any unofficial site.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full PAN, Aadhaar, bank account numbers, passwords or OTPs.
Keep GSTINs only for the current task; show only the last four digits of any PAN or bank account back to the user.

## Reply

First line: ready to generate or what is missing.
Then the filled details in short lines, then ask "Generate now?".

## Sources

https://ewaybillgst.gov.in/
https://www.gst.gov.in/
