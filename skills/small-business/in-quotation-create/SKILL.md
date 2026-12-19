---
name: in-quotation-create
description: Make a quotation or proforma invoice as a PDF and turn it into an invoice on acceptance (quotation, estimate, proforma invoice, GST).
homepage: https://www.gst.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📝" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["contractors", "freelancers", "small manufacturers"],
        "evidence": "https://www.gst.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Create a quotation or estimate

## When to use

- "Quotation banao 50 chairs ka"
- "Make a proforma invoice for a website job of Rs 40,000."
- "Quotation accept ho gaya, invoice bana do."

## What you need

Your business name, address, GSTIN (if registered), the customer's name and address, the items with quantity, rate and GST rate, validity days, and payment terms.
Ask for any that is missing. Do not invent a GSTIN or rate.

## Steps

1. Collect the details above. Confirm the GST rate for each item with the user or https://www.gst.gov.in/.
2. Number the quotation with a simple series the user chooses (for example Q-001). Add date and validity.
3. Compute each line (quantity x rate), the taxable total, GST per line (CGST and SGST for the same state, IGST for another state) and the grand total. Show the table to the user.
4. Generate the PDF locally with the tools you have. Keep the layout plain: header, customer block, item table, totals, terms, signature line. Do not run shell commands built from user text.
5. Say a quotation or proforma is not a tax invoice and is not for claiming input credit.
6. When the user says the quote is accepted, copy the items into an invoice with a new invoice number, the GST invoice details and the date, and ask the user to check before issuing.
7. Show the PDF or text for review. The user sends it to the customer themselves unless they ask you to send it and approve the message.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep customer GSTIN or addresses after the task unless the user asks you to save them.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Give the grand total and validity first, then the file, then the question "Send as is or change something?".

## Sources

https://www.gst.gov.in/
