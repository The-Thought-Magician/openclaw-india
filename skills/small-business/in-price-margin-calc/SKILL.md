---
name: in-price-margin-calc
description: Work out selling price with GST and margin from your cost, and check against MRP (margin, markup, GST price, selling price, kirana).
homepage: https://www.gst.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🏷️" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["home bakers", "kirana owners", "shopkeepers"],
        "evidence": "https://www.gst.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Selling price and margin

## When to use

- "50 rupaye cost hai, 20% margin ke saath rate kya rakhun"
- "Cost Rs 80, GST 12%, what price gives 25% margin?"
- "MRP 120 hai, kitna discount de sakta hoon?"

## What you need

The cost per item, whether it includes GST, the GST rate, and the margin or markup the user wants. Optional: MRP and the user's sale price.
Ask for the GST rate if it is not given; point to https://www.gst.gov.in/ to confirm it.

## Steps

1. Ask whether the user means margin (profit as a share of the selling price) or markup (profit as a share of cost). Show both when it is unclear.
2. Compute: selling price before GST = cost / (1 - margin), or cost x (1 + markup). Then add GST at the given rate and show the final price.
3. If the cost includes GST, and the user is GST-registered, take out the input tax credit as the user states; if unsure, ask. Do not give tax advice.
4. Check the final price against MRP: a seller cannot charge above MRP. If the price is above MRP, say so and give the highest allowed margin.
5. Show the profit per item in rupees and, if the user gives quantity, in total. Round to the nearest rupee.
6. Show the working in two or three lines so the user can repeat it.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Give the final selling price first, then the profit per item, then the working.

## Sources

https://www.gst.gov.in/
