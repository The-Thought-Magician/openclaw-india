---
name: in-gst-amend-registration
description: Add a branch or change address, phone or signatory in GST registration through the amendment form (GST amendment, additional place of business).
homepage: https://services.gst.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🏪",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "small-business",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "traders"
      ],
      "evidence": "https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf",
      "checked": "2026-12-19"
    }
  }
---

# Add place of business or amend GST details

## When to use

- "dusri dukaan add karni hai GST me"
- "Change my GST address and mobile number"
- "Add an authorised signatory to my GST registration"

## What you need

GSTIN and GST login, the change wanted, and proof for it: rent agreement or electricity bill for an address, ID and photo for a signatory. The user logs in themselves.

## Steps

1. Open https://services.gst.gov.in/ in the OpenClaw browser and let the user log in; stop at captcha or OTP for the user to type.
2. Go to the registration amendment option (Amendment of Registration, non-core or core fields) and read the fields on the page.
3. Explain that non-core changes and core changes are handled differently, and core changes (such as address or adding a place of business) may need officer approval; read the page for which fields are which.
4. Fill only the fields the user confirmed and upload the documents the page asks for; check file type and size limits shown.
5. Show every changed value next to the old one before saving.
6. After submission, note the ARN and tell the user to track status on the portal; if the page errors, give the exact message and retry later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's identity or business papers after the task.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: what was changed and the ARN if one was issued. Then the next action.

## Sources

https://services.gst.gov.in/
