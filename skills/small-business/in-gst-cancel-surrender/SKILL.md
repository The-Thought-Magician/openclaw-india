---
name: in-gst-cancel-surrender
description: Guide GST cancellation (REG-16) when a business closes, with a pending-returns check (GST cancel, surrender, REG-16, band dukaan).
homepage: https://services.gst.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🚪",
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
        "closed shops"
      ],
      "evidence": "https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf",
      "checked": "2026-12-19"
    }
  }
---

# Cancel or surrender GST

## When to use

- "dukaan band ho gayi GST cancel karna hai"
- "How do I surrender my GST registration?"
- "GST cancel karne se pehle kya return bharna hoga?"

## What you need

GSTIN and GST login, the reason and date of closure, stock held on that date, and the list of returns filed. The user logs in themselves.

## Steps

1. Open https://services.gst.gov.in/ in the OpenClaw browser and let the user log in; stop at captcha or OTP for the user to type.
2. Check the filed and pending returns in the returns dashboard. Pending returns and dues often have to be cleared first; read the page and tell the user which are pending.
3. Find the application for cancellation of registration option and read the form fields: reason, date, details of stock and tax liability.
4. Fill only values the user confirmed. Explain that stock in hand on the date of cancellation can have a tax effect and to confirm with the accountant.
5. Show the full form to the user before saving.
6. After submission, note the ARN and tell the user to file the final return after the officer's order, as the portal states.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's identity or business papers after the task.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: pending returns or dues, if any. Then what was submitted, the ARN and the next action.

## Sources

https://services.gst.gov.in/
