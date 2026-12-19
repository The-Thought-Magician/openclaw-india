---
name: in-invoice-create
description: Make a GST tax invoice or bill of supply PDF from a typed or spoken description of items and buyer (invoice banao, GST bill, kirana bill).
homepage: https://www.cbic.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🧾" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en", "ta", "te", "mr"],
        "users": ["freelancers", "kirana owners", "shopkeepers", "women home sellers"],
        "evidence": "https://khatabook.com/ta/about/",
        "checked": "2026-12-19",
      },
  }
---

# Create a GST invoice from chat

## When to use

- "Sharma ji ko 10 kg chawal, 5 kg dal ka bill bana do"
- "invoice banao 5000 ka"
- "Invoice banao 5000 ka"
- The user sends the document or details for this task in chat.

## What you need

Seller name, address and GSTIN; buyer name and, if a business, GSTIN; items with quantity and price; the place of supply.
Whether the seller is registered (tax invoice) or under composition or unregistered (bill of supply). Ask for what is missing; never guess a price or GSTIN.

## Steps

1. Ask which document is needed: tax invoice or bill of supply.
2. Collect each item with quantity, unit and price. For each, ask the GST rate and HSN, or use `in-gst-rate-hsn-lookup`.
3. Check the mandatory fields of CGST Rule 46 on https://www.cbic.gov.in/: seller name, address and GSTIN, invoice number and date, buyer details when needed, HSN, description, quantity, taxable value, rate and tax, place of supply, signature.
4. Number the invoice in a running series and never repeat a number. Ask the user for the last number used.
5. Split tax correctly: CGST and SGST within the state, IGST across states.
6. Make the PDF locally with the totals and the amount in words. Show the draft in chat and ask for corrections before saving.
7. Do not send it; use `in-invoice-send-whatsapp` for that. If a required field is missing, say so rather than leaving it blank. This is an explanation of the official process, not tax advice; for a decision, point to the official helpline on the linked page or to a CA.

## Privacy

Do not store customer phone numbers or addresses beyond what the task needs.
Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

First line: invoice number, buyer and total.
Then the line items and the PDF file. Ask if anything needs correction.

## Sources

https://www.cbic.gov.in/
https://khatabook.com/ta/about/
