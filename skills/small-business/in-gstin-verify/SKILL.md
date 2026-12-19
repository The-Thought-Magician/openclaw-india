---
name: in-gstin-verify
description: Check if a supplier GSTIN is active, its trade name and return filing regularity before you buy (GSTIN check, GST number verify, search taxpayer).
homepage: https://services.gst.gov.in/services/searchtp
metadata:
  {
    "openclaw": { "emoji": "✅", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "small-business",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["buyers", "traders"],
        "evidence": "https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Verify a supplier GSTIN

## When to use

- "is GST number ko check karo 27ABCDE1234F1Z5"
- "Is this GSTIN valid?"
- The user sends the document or details for this task in chat.

## What you need

The 15-character GSTIN.
The user at their machine to type the captcha, or to send it in chat for this one use.

## Steps

1. Check the format first: 15 characters, state code, PAN, entity number, Z and a check character. Say if the format is wrong and stop.
2. Open https://services.gst.gov.in/services/searchtp in the OpenClaw browser. It is a public search with no login.
3. Enter the GSTIN. Ask the user to read or type the captcha; do not try to solve it.
4. Read the result: legal and trade name, status (active, cancelled or suspended), registration date, and the return filing status if shown.
5. Compare the name with what the user expected. If the status is not active, say so plainly.
6. If the site is down, shows an error or the page has changed, say so and give the link. There is no open API; do not use unofficial lookup sites.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Keep the GSTIN only while checking.
Never store full PAN, Aadhaar or bank account numbers; the PAN inside a GSTIN is not to be shown in full back.

## Reply

First line: active or not active, and the trade name.
Then filing status and any mismatch, then a plain advice to check before paying.

## Sources

https://services.gst.gov.in/services/searchtp
https://www.gst.gov.in/
