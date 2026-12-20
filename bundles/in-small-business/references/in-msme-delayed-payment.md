---
name: in-msme-delayed-payment
description: Draft and file an MSME delayed payment complaint against a buyer who has not paid in 45 days (Samadhaan, ODR, MSME, buyer ne paisa nahi diya).
homepage: https://odr.msme.gov.in/
metadata:
  {
    "openclaw": { "emoji": "⚖️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "small-business",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["contractors", "small manufacturers", "suppliers"],
        "evidence": "https://samadhaan.msme.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# File an MSME delayed payment complaint

## When to use

- "Buyer ne 3 mahine se paise nahi diye, kya karun"
- "MSME delayed payment complaint banao"
- "Which portal do I use for a delayed payment claim now?"

## What you need

The user's Udyam registration number, buyer name and address, invoice numbers, dates and amounts, delivery or acceptance proof, and the date payment was due.
The user must be logged in to the portal in the OpenClaw browser.

## Steps

1. Check eligibility: the supplier should hold Udyam registration, and the Act sets the payment period at 45 days from acceptance of goods or services (MSMED Act 2006, s.15). Say this is the Act's rule and ask the user to confirm the dates.
2. Open https://samadhaan.msme.gov.in/ and read the notice on the home page. Per that notice, new delayed-payment applications are filed at the MSME ODR portal https://odr.msme.gov.in/. Samadhaan keeps case status and reports. If the portal does not load or fails a security check, tell the user and do not work around it; ask them to retry later.
3. Prepare the facts in a table: invoice number, date, amount, due date, days overdue, part payments. To compute interest, use the `in-msme-interest-calc` skill.
4. In the browser, go to the filing page and fill only what the user gave: supplier details, buyer details, invoice and amount fields, and attachments. Never guess a field; leave it and ask.
5. Stop at the final review page. Show the full application and attachments, then follow the Approval rule.
6. The user types any OTP or captcha. After filing, note the acknowledgement or case number the portal shows and give it to the user.
7. If the page layout differs from this, describe what you see and ask the user which option matches. For legal action beyond the portal, point to a lawyer or the district MSE Facilitation Council.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Keep only the case number and invoice numbers if the user wants a reminder to check status. Do not keep Udyam or buyer GST numbers in full.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Say whether the application is ready or filed, give the case number if any, then the next date to check status.

## Sources

https://samadhaan.msme.gov.in/
https://odr.msme.gov.in/
