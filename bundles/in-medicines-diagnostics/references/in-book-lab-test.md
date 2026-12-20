---
name: in-book-lab-test
description: Book a home blood sample collection on the lab's own site after approval (home collection, blood test at home, ghar par sample, lab booking).
metadata:
  {
    "openclaw": { "emoji": "🧪", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "salaried", "families"],
        "evidence": "https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-08/The%20Virtual%20Pillbox_Trends%20Shaping%20E-Pharmacy%20Today.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Book a home sample collection

## When to use

- "Kal subah ghar pe sample bulao"
- "Book a home collection for a thyroid and sugar test tomorrow"
- "Papa ke liye blood test ghar par book karo"

## What you need

Which lab site the user wants (they must name it and be logged in), the tests (from a doctor's prescription if possible), patient name and age, address, pincode, and the preferred slot.

## Steps

1. Ask the user which lab site to use. Do not pick a lab or give its URL from memory; ask the user for the link or open the lab's site they name.
2. Open that site in the OpenClaw browser, with the user logged in. If the user is not logged in, ask them to log in and type any OTP.
3. Add the tests from the prescription by name. If a name is unclear, ask the user rather than choose.
4. Enter the patient, address, pincode and slot only with values the user gave.
5. Read the cart: tests, collection charge, total and slot. Show it to the user.
6. Stop before payment. Wait for approval (see Approval), then let the user pay on their own.
7. Note any fasting instructions the site shows and tell the user.
8. If a captcha appears, stop and ask the user to solve it in the browser window. If the page is down or does not load, say so, ask the user to try again later and do not guess. If the page layout has changed and a field named here is missing, tell the user and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the address, phone, prescription or card details after the task.

## Reply

Reply in the user's language. First line: slot, tests and total, ready for approval. Then fasting notes and the next action.

## Sources

https://www.ipsos.com/sites/default/files/ct/publication/documents/2025-08/The%20Virtual%20Pillbox_Trends%20Shaping%20E-Pharmacy%20Today.pdf
