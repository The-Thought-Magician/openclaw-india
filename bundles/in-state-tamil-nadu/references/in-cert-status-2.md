---
name: in-cert-status-2
description: Check the status of a Tamil Nadu e-District certificate application from an application number or SMS (application status, e-District, TN eSevai).
homepage: https://tnedistrict.tn.gov.in
metadata:
  {
    "openclaw": { "emoji": "🔎", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-tamil-nadu",
        "access": "browser_login",
        "languages": ["ta", "en"],
        "users": ["everyone"],
        "evidence": "https://www.dtnext.in/amp/story/news/tamilnadu/pay-certificate-most-wanted-docu-in-e-sevai-centres",
        "checked": "2026-12-19",
      },
  }
---

# Track a certificate application

## When to use

- "Enga application status enna?"
- "என் விண்ணப்ப நிலை"
- "என் விண்ணப்ப நிலை என்ன?"
- The user sends a document or screenshot about this task.

## What you need

The application number (or the SMS text) and the registered mobile number. The user logs in themselves.
If something is missing, ask for it before starting.

## Steps

1. Read the SMS or receipt if sent and note the application number and service name.
2. Open https://tnedistrict.tn.gov.in in the OpenClaw browser and go to the status page; there is no public API.
3. Ask the user to log in or type the OTP. Enter the application number and read the status: stage, date, and any remark.
4. Explain the stage in plain words. If rejected or pending for long, tell the user to contact the taluk office or e-Sevai centre that handled it.
5. If a captcha or OTP appears, stop and ask the user to type it; never guess or bypass it.
6. If the page is down, slow or looks different from these steps, tell the user, give the link and ask them to try later or visit the local office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, passwords or document photos after the task.

## Reply

Reply in the user's language (Tamil, English or Tanglish), short.
Put the key fact first (status, amount, due date or answer), then the next action.
If you could not confirm something on the official page, say so and give the link.

## Sources

https://tnedistrict.tn.gov.in
