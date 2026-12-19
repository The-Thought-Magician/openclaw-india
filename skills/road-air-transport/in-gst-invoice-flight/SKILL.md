---
name: in-gst-invoice-flight
description: Get a GST invoice or reimbursement receipt for a flight, bus or cab ticket from the airline, travel site or operator (GST invoice, GSTIN, tax invoice).
homepage: https://www.gst.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🧾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["salaried", "shopkeepers"],
        "evidence": "https://www.gst.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Get GST invoice or reimbursement receipt for a ticket

## When to use

- "Flight ka GST invoice chahiye"
- "I need a GST invoice for my bus ticket for reimbursement"
- "Office ke liye cab ka receipt aur GSTIN invoice kaise milega?"

## What you need

The booking (PNR or ticket number), the company's GSTIN and legal name for a GST invoice, and where it was booked.
The user must be signed in to that account.

## Steps

1. Open the booking account on the airline, travel site or operator's page in the OpenClaw browser. Find Invoice, Download invoice or Add GST details.
2. If the booking needs the company GSTIN added, enter the GSTIN and name exactly as the user gives. Many sites allow this only before the journey or within a window the site states; read that on the page.
3. Show the user the details to be saved and wait for approval (see Approval) before submitting. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
4. Download the invoice and check that it shows the GSTIN, the invoice number, the date and the tax. If it does not, tell the user and explain they may ask the seller to re-issue it.
5. If the site gives only a receipt, say that a receipt may not be a GST invoice. Read the GST portal (https://www.gst.gov.in/) for what a GSTIN is; do not give tax advice. If the page is down, has changed, or does not show what you need, say so, link the official page and ask the user to check it there. Do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the GSTIN or company details beyond this task. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: invoice found or not. Then what it shows and the next step.

## Sources

https://www.gst.gov.in/
