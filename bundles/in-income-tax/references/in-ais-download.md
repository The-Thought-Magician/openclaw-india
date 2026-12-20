---
name: in-ais-download
description: Log in to the income tax portal on your machine and download AIS, TIS and Form 26AS files (AIS download, 26AS download, TIS).
homepage: https://www.incometax.gov.in/iec/foportal/
metadata:
  {
    "openclaw": { "emoji": "📥", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "income-tax",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["investors", "salaried"],
        "evidence": "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ais-annual-information-statement",
        "checked": "2026-12-19",
      },
  }
---

# Download AIS, TIS and 26AS

## When to use

- "Mera 26AS download kar do"
- "Download my AIS and TIS for this year"
- "AIS PDF chahiye, nikaal do"

## What you need

The user at their own computer with the OpenClaw browser enabled, their PAN as login ID (the user types it), and the year. The user completes any OTP or Aadhaar step. There is no public API.

## Steps

1. Open https://www.incometax.gov.in/iec/foportal/ in the OpenClaw browser and ask the user to log in; wait for them to finish the password, OTP and captcha.
2. Follow the official help page for AIS to reach the Annual Information Statement from the user's dashboard; the help page says AIS can be downloaded as PDF, JSON or CSV.
3. Pick the financial year the user asked for. Choose the format the user wants; default to PDF for reading and JSON for filing tools.
4. For Form 26AS, use the link to view Form 26AS on the portal, which opens TRACES; tell the user a second login or confirmation may be needed there.
5. Save only to the user's Downloads folder, tell them the file name, and offer to explain it (`in-ais-explain`, `in-26as-explain`).
6. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves, or send it in chat for this one use.
7. If the portal is down, shows a maintenance notice, or the page looks different from these steps, tell the user, do not retry in a loop, and point to the linked official help page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Do not keep the user's documents, income figures or login details after the task.

## Reply

Reply in the user's language. First line: which files were downloaded and where. Then the next action.

## Sources

https://www.incometax.gov.in/iec/foportal/
https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/ais-annual-information-statement
https://traces.tdscpc.gov.in/
