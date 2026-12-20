---
name: in-shop-bill-voice
description: Make a simple bill or GST invoice PDF from a spoken list of items (invoice, bill banao, GST, dukaan)
metadata: {"openclaw": {"emoji": "🧾"}, "india": {"area": "language-access", "access": "document", "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"], "users": ["shopkeepers"], "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai", "checked": "2026-12-19"}}
---

# Make a bill by voice

## When to use

- "2 kilo chawal 1 tel ka bill banao"

## What you need

The item list with quantity and price for each, by voice or text.
For a GST invoice also the shop name, address, GSTIN and the GST rate for each item as the user states it, and the buyer name if wanted.

## Steps

1. Transcribe the list and repeat each line back (item, quantity, unit price) for confirmation.
2. If a price is missing, ask for it. Never invent a price or a GST rate; if the user is unsure of the rate, tell them to check the GST rate with their accountant or the official GST site.
3. Compute line totals, the subtotal, any GST the user gave rates for, and the grand total. Show the working.
4. Make a PDF with shop name, date, bill number, the lines and totals, and send it to the user.
5. Note that a simple bill is not a valid tax invoice unless the shop details and GSTIN are on it.

## Privacy

Keep no customer phone numbers. Show a GSTIN only on the invoice the user asked for; do not store it beyond the task unless the user asks.

## Reply

Reply in the language the user wrote or spoke in, in the same script; if unsure, ask once which language they want.
First line: the grand total. Then the bill lines. Offer to change any line before sending the PDF on.

## Sources

https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai
