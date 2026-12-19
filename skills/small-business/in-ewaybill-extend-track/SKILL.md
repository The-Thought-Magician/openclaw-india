---
name: in-ewaybill-extend-track
description: Check an e-way bill's validity and extend it when a vehicle is delayed (e-way bill, EWB, extend validity, vehicle delay).
homepage: https://ewaybillgst.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🚚",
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
        "traders",
        "transporters"
      ],
      "evidence": "https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf",
      "checked": "2026-12-19"
    }
  }
---

# Extend or check e-way bill

## When to use

- "e-way bill expire hone wala hai"
- "Extend my e-way bill, truck is stuck"
- The user sends an e-way bill number and asks if it is still valid.

## What you need

The e-way bill number, the GST login of the user (or transporter) on the portal, the reason for delay and the current location of the vehicle. Ask for what is missing.

## Steps

1. Open https://ewaybillgst.gov.in/ in the OpenClaw browser and let the user sign in themselves.
2. Stop at any captcha or OTP and ask the user to type it.
3. Find the e-way bill by its number and read: validity date and time, vehicle number, from and to places.
4. If the user wants an extension, find the extend validity option in the e-way bill menu and read the conditions shown on the page; the allowed time window and reasons are set by the rules.
5. Fill only: current place, remaining distance, reason for extension, vehicle number and the other fields the page asks for, with values the user confirmed.
6. If the page rejects the extension, show the exact message and tell the user to check the rule on the portal or ask their accountant; do not retry repeatedly.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's identity or business papers after the task.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: the e-way bill number, valid until date and time, and vehicle. Then the next action.

## Sources

https://ewaybillgst.gov.in/
