---
name: in-gst-file-return-assisted
description: Fill a NIL or ready GST return in your logged-in browser and stop before EVC or DSC submit (GSTR-1, GSTR-3B, NIL return, EVC).
homepage: https://return.gst.gov.in/returns/auth/dashboard
metadata:
  {
    "openclaw": { "emoji": "📝", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "small-business",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["shopkeepers", "small traders"],
        "evidence": "https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf",
        "checked": "2026-12-19",
      },
  }
---

# File a GST return with approval

## When to use

- "nil GST return file karo"
- "Please help me file my GSTR-3B for this month"
- The user sends the document or details for this task in chat.

## What you need

The GSTIN, the return type (GSTR-1, GSTR-3B and so on) and the month or quarter.
For a non-NIL return, the figures or the files the user has prepared.
The user logged in to the GST portal in the OpenClaw browser, with their registered mobile free for the EVC OTP.

## Steps

1. Ask which return and which period. Confirm with the user whether it is really NIL (no sales, no purchases, no tax to pay).
2. Open https://return.gst.gov.in/returns/auth/dashboard. If not logged in, ask the user to log in and type the captcha and OTP themselves.
3. Select the financial year, period and the return, then open it. Read what the portal already shows (auto-populated data, any amount payable).
4. If the portal shows tax payable or data that does not match what the user said, stop and tell the user. Do not file a NIL return over real figures.
5. Fill only the fields the user has confirmed. Show a summary of every entered value and the final amount.
6. Stop before the preview-and-submit step and before the EVC or DSC step. The user confirms, then types the EVC OTP themselves.
7. If the page is down or has changed, say so and link the dashboard to retry later. GST filing APIs are only for GST Suvidha Providers, so do not look for one.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full PAN, Aadhaar, bank account numbers, passwords or OTPs.
Keep GSTINs only for the current task; show only the last four digits of any PAN or bank account back to the user.

## Reply

First line: what is filled and whether anything is payable.
Then the values entered, then the single next action for the user (give OTP, or confirm).

## Sources

https://return.gst.gov.in/returns/auth/dashboard
https://www.gst.gov.in/
