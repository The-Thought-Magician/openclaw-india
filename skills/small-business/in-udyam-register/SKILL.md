---
name: in-udyam-register
description: Walk an owner through Udyam registration, fill the form from Aadhaar, PAN and business details and pause for OTP (Udyam, MSME certificate).
homepage: https://udyamregistration.gov.in/UdyamRegistration.aspx
metadata:
  {
    "openclaw": { "emoji": "🏭", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "small-business",
        "access": "browser_login",
        "languages": ["hi", "en", "ta", "mr"],
        "users": ["rural artisans", "shopkeepers", "women entrepreneurs"],
        "evidence": "https://udyamregistration.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Register for Udyam

## When to use

- "Udyam registration kaise karni hai meri dukaan ka"
- "mujhe MSME certificate chahiye"
- "How do I register my small workshop for Udyam?"

## What you need

Aadhaar number with the mobile linked to it, PAN of the business or owner, business name and type, address, activity and NIC code, investment and turnover, and bank account details.
Ask for what is missing.

## Steps

1. Open https://udyamregistration.gov.in/UdyamRegistration.aspx in the OpenClaw browser on the user's machine. If the page is down or has changed, say so and ask the user to try later.
2. Enter the owner's Aadhaar number and name as the page asks. The user types the Aadhaar OTP and any captcha.
3. Choose the organisation type and enter PAN. Fill each page from what the user confirmed. Use the portal's own field labels.
4. Add business name, address, start date, bank details, NIC activity, and investment and turnover figures. If the user does not know a figure, ask. Do not guess.
5. Stop at the final page. Read all values back and wait for approval.
6. After submission, tell the user to save the Udyam number and the certificate the portal gives. The portal gives it free; if any site asks money for it, tell the user to check that the site is the official one.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep Aadhaar, PAN, OTP or bank details. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short. First line: which step of the form you are on. Then what you need from the user.

## Sources

https://udyamregistration.gov.in/UdyamRegistration.aspx
https://udyamregistration.gov.in/
