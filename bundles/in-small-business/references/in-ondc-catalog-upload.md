---
name: in-ondc-catalog-upload
description: Prepare a product list with GST and images and upload it to your chosen ONDC seller app (ONDC catalogue, add items, kirana online).
homepage: https://ondc.org/
metadata:
  {
    "openclaw": { "emoji": "🛒", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "small-business",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["kirana owners", "shopkeepers"],
        "evidence": "https://www.clickpost.ai/blog/ondc-statistics",
        "checked": "2026-12-19",
      },
  }
---

# Upload a catalogue to ONDC

## When to use

- "Mere items ONDC me daalo"
- "Make a product list of my kirana for my ONDC seller app."
- The user sends a price list, photos or a ledger of items.

## What you need

The seller app the user already uses and its login, and the item list: name, brand, pack size, price or MRP, GST rate, stock and a clear photo.
If the user has no seller app, use `in-ondc-seller-onboard` first.

## Steps

1. Read the user's list and put it in a table: item, brand, size and unit, MRP, selling price, GST rate, stock, photo. Flag missing fields and ask. Do not guess a GST rate; ask the user or point to https://www.gst.gov.in/ rate finder to check.
2. Check that the selling price is not above MRP. Use `in-price-margin-calc` if the user wants help with prices.
3. Each seller app has its own dashboard and bulk-upload format. Open the user's app in the browser with the user logged in, find the catalogue or inventory section, and follow the app's own upload template. Do not use ONDC network APIs; they need a registered network participant (protocol docs are at https://github.com/ONDC-Official).
4. Add items one by one or fill the template with the table. Leave unknown fields blank and ask.
5. The user types any OTP or captcha. If the app is down or the layout differs, describe what you see and ask the user.
6. Stop before the final publish or save step. Show the items and prices, then follow the Approval rule.
7. After publishing, ask the user to check a few items on the buyer side.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the seller app login or bank details.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Say how many items are ready, how many are missing details, and the next action.

## Sources

https://ondc.org/
https://github.com/ONDC-Official
https://www.clickpost.ai/blog/ondc-statistics
