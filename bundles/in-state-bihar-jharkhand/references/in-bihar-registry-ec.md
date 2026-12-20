---
name: in-bihar-registry-ec
description: Check Bihar property registration market value, stamp duty and search encumbrance details (registry kharcha, EC, MVR, stamp duty Bihar).
homepage: https://registration.bihar.gov.in
metadata:
  {
    "openclaw": { "emoji": "📜", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["landowners", "salaried"],
        "evidence": "https://patnapress.com/?p=36676",
        "checked": "2026-12-19",
      },
  }
---

# Bihar property registration and encumbrance certificate

## When to use

- "registry kharcha kitna lagega"
- "EC nikalna hai Bihar"
- "Find the market value of my plot in Bihar"

## What you need

District, circle or mauza, plot or khata details, and the type of property (land, flat). For an EC, the property details and the period to search.

## Steps

1. Open https://registration.bihar.gov.in in the browser. This portal did not respond when last checked; if it fails, tell the user and suggest retrying or asking the sub-registrar office.
2. For cost: find the market value (MVR) or stamp duty calculator link. Enter district, area and property type as the page asks and read the result. Do not state rates from memory.
3. For an EC: find the encumbrance search or certificate link. Enter the property details and period, and read what the page returns.
4. If a fee payment is needed to fetch a certificate, show the amount and stop for approval.
5. If the page asks for a captcha or OTP, stop and ask the user to type it in the browser themselves.
6. If the registration site is down, times out or has changed so that the fields below no longer match, do not guess. Tell the user, give the linked official page, and suggest trying again later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short. First line: the value, duty or EC result. Then the next step and who to ask (sub-registrar office) for legal questions.

## Sources

https://registration.bihar.gov.in
https://patnapress.com/?p=36676
