---
name: in-order-medicine-online
description: Prepare an online pharmacy cart from a prescription on the user's own account; the user pays (order dawai online, 1mg, PharmEasy, Apollo)
metadata:
  {
    "openclaw": { "emoji": "🛒", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "salaried"],
        "evidence": "https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-08/The%20Virtual%20Pillbox_Trends%20Shaping%20E-Pharmacy%20Today.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Order medicines for me

## When to use

- "Ye prescription Tata 1mg pe order kar do"
- "Order these medicines from PharmEasy"
- "Meri dawai Apollo pe cart mein daal do"

## What you need

The prescription photo, the pharmacy site the user wants (1mg, PharmEasy or Apollo), the delivery address, and the user's logged-in account.

## Steps

1. Ask which pharmacy site to use. Open its site in the OpenClaw browser on the user's own login. Use only the site's official address that the user gives or is already open.
2. Read the prescription. List each medicine, strength and quantity and ask the user to confirm. Ask about anything unclear. Do not substitute a brand without the user's yes.
3. Search and add each item to the cart. Upload the prescription where the site asks for it.
4. Show the cart: items, strengths, quantities, prices, delivery address and total. Stop there.
5. The user checks the cart and pays by themselves. You must not submit the order or enter any payment detail.
6. If an item is out of stock, say so and offer the in-generic-alternative skill. If the site shows a captcha, an OTP or a changed layout, stop and ask the user to take over.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the prescription photo, address or card numbers after the task.

## Reply

Answer in the user's language, short, with the key fact first, then the next action.
Use plain words and say what you could not confirm.

## Sources

https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-08/The%20Virtual%20Pillbox_Trends%20Shaping%20E-Pharmacy%20Today.pdf
