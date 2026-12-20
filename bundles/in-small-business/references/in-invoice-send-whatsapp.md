---
name: in-invoice-send-whatsapp
description: Send an invoice with a UPI payment request or QR to the customer by WhatsApp or SMS from your own account (bill bhejo, UPI link, payment QR).
homepage: https://www.npci.org.in/what-we-do/upi/upi-linking-specs
metadata:
  {
    "openclaw": { "emoji": "📤" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["freelancers", "kirana owners", "shopkeepers"],
        "evidence": "https://www.npci.org.in/what-we-do/upi/product-statistics",
        "checked": "2026-12-19",
      },
  }
---

# Send invoice and payment link

## When to use

- "customer ko bill bhej do UPI link ke saath"
- "Send this bill to the customer with a UPI link"
- The user sends the document or details for this task in chat.

## What you need

The invoice PDF or its details, the customer's name and number, the amount, and the seller's own UPI ID.
The user's own WhatsApp or SMS app, since the message goes from their account.

## Steps

1. Check the invoice total with the user and the UPI ID they want money sent to.
2. Build the UPI payment link or QR text from the amount, the UPI ID and the invoice number as the note. Follow the link format in the NPCI linking specs at https://www.npci.org.in/what-we-do/upi/upi-linking-specs.
3. Write a short message for the customer: greeting, invoice number, amount, the link and a thank you.
4. Show the message and the invoice attachment to the user.
5. Send nothing yourself. Ask the user to press send from their own WhatsApp or SMS. If a tool to send from their account exists, use it only after an explicit yes in chat.
6. Never ask the customer for a UPI PIN, and say in the message that nobody needs a PIN to receive money.

## Privacy

Do not keep customers' phone numbers after the message is sent.
Never store full bank account or card numbers; show only the last four digits back.

## Reply

First line: message ready, with amount and customer name.
Then the message text and "Send it?".

## Sources

https://www.npci.org.in/what-we-do/upi/upi-linking-specs
https://www.npci.org.in/what-we-do/upi/product-statistics
