---
name: in-gst-register
description: Prepare documents and fill the GST REG-01 registration form, pausing for OTP and submit (GST registration, naya GST number, GSTIN).
homepage: https://reg.gst.gov.in/registration/
metadata:
  {
    "openclaw": { "emoji": "🏪", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "small-business",
        "access": "browser_login",
        "languages": ["hi", "en", "gu", "ta"],
        "users": ["freelancers", "online sellers", "shopkeepers"],
        "evidence": "https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Apply for GST registration

## When to use

- "GST number lena hai, kya documents chahiye"
- "need GST registration for online selling"
- "Need GST registration for online selling"
- The user sends the document or details for this task in chat.

## What you need

The applicant's PAN, mobile number and email, business name and type, address proof, bank account details, photo and the owner's ID.
The user at their own machine for the OTPs.

## Steps

1. Ask the business type (proprietor, partnership, company), state and whether it sells online. Use `in-gst-threshold-check` first if the user is unsure that registration is needed.
2. Read the document list for the business type on https://tutorial.gst.gov.in/ and check what the user already has. Name each missing item.
3. Open https://reg.gst.gov.in/registration/ in the OpenClaw browser. Part A takes PAN, mobile and email; the user types the two OTPs themselves.
4. Fill Part B from the documents, one section at a time: business details, promoters, authorised signatory, place of business, goods or services, bank details. Do not guess any field.
5. After Part A the portal gives a temporary reference number; ask the user to note it.
6. Stop before the verification and submit step. The user confirms, then signs with EVC or DSC and types the OTP themselves.
7. If the site is down, has changed or the upload fails, say so and link the registration page. There is no public API. This is an explanation of the official process, not tax advice; for a decision, point to the official helpline on the linked page or to a CA.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full PAN, Aadhaar, bank account numbers, passwords or OTPs.
Keep GSTINs only for the current task; show only the last four digits of any PAN or bank account back to the user.

## Reply

First line: what is ready and what is missing.
Then the next field or document, and what the user must do (OTP, signing).

## Sources

https://reg.gst.gov.in/registration/
https://tutorial.gst.gov.in/
