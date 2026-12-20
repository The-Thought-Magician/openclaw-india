---
name: in-rti-file
description: File an RTI online on rtionline.gov.in for central public authorities, or point to the state RTI portal (RTI online, PIO, first appeal).
homepage: https://rtionline.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📬", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "legal-police",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://rtionline.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# File RTI online

## When to use

- "RTI online file karo"
- "File an RTI with the Ministry of Railways online"

## What you need

The drafted RTI text (use in-rti-draft-2 if there is none), the central department, and the user's details. The user pays and types any OTP or captcha.

## Steps

1. Check that the body is a central public authority. https://rtionline.gov.in/ files RTIs and first appeals for central public authorities only (checked 2026-12-19). For a state body, tell the user to use the state's RTI portal and check it is official.
2. Open https://rtionline.gov.in/ in the OpenClaw browser and go to the submit request option.
3. Fill the form fields from the user's text: ministry or department, the text of the request, and the applicant's details. Pick the authority from the list shown.
4. The user pays the fee on the payment page; do not enter any PIN. If the page is down, has changed or shows a captcha, tell the user and ask them to type the captcha.
5. Show the complete form and wait for yes before submitting. After submitting, tell the user to note the registration number for the status check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Keep case details only for this task and do not save them to memory or files.

## Reply

Reply in the user's language, short, with the key fact first, then the next action.
First line: filed or not, and the registration number if shown. Then the date to expect a reply as the portal shows it.

## Sources

https://rtionline.gov.in/
