---
name: in-barcode-catalog-help
description: Turn shelf photos or supplier bills into an item list with units and prices (kirana catalogue, stock list, bill OCR, item master).
homepage: https://www.gst.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🏷️"
    },
    "india": {
      "area": "small-business",
      "access": "document",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "kirana",
        "shopkeepers"
      ],
      "evidence": "https://www.gst.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# Product catalogue from photos

## When to use

- "is bill se saara item list bana do"
- "Make a price list from these shelf photos"
- The user sends a photo of a supplier bill or a shelf and wants a clean catalogue.

## What you need

One or more clear photos or PDFs of supplier bills or shelves. Ask whether the prices wanted are purchase price, selling price or MRP.

## Steps

1. Read each photo; if text is blurry or cut off, ask for a closer photo instead of guessing.
2. Pull out for each line: item name, brand, pack size and unit (kg, g, L, ml, piece), quantity, rate, and HSN code or GST rate if printed on the bill.
3. Merge duplicates and write one row per item: name, unit, purchase price, selling price or MRP if given, GST rate if printed.
4. Mark every value you are unsure of with "?" and list those rows at the end for the user to confirm.
5. Do not make up barcodes, HSN codes or GST rates. For the GST rate of an item, send the user to the official GST rate finder on https://www.gst.gov.in/ or their accountant.
6. Return the list as a table the user can copy into a sheet, and offer a CSV text block.

## Privacy

Do not keep the user's identity or business papers after the task.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: how many items you found and how many need checking. Then the table.

## Sources

https://www.gst.gov.in/
