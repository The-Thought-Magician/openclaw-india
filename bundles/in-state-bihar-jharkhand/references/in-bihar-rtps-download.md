---
name: in-bihar-rtps-download
description: Download or verify an issued RTPS Bihar certificate using the submission ID (RTPS certificate download, verify certificate, Bihar).
homepage: https://serviceonline.bihar.gov.in/officials/resources/homePage/10/loginEnglish.htm
metadata:
  {
    "openclaw": { "emoji": "⬇️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["jobseekers", "students"],
        "evidence": "https://indianmasterminds.com/news/bihar-rtps-portal-applications-disposal-panchayat-232852/",
        "checked": "2026-12-19",
      },
  }
---

# Download RTPS certificate by submission ID

## When to use

- "certificate download karna hai"
- "RTPS certificate verify"
- "Download my income certificate from RTPS"

## What you need

The submission ID or application number, printed on the acknowledgement or sent by SMS. If the user lost it, ask them to check SMS and email, or the applying account.

## Steps

1. Open https://serviceonline.bihar.gov.in/officials/resources/homePage/10/loginEnglish.htm in the browser; it offers verify and download by submission ID.
2. Enter the submission ID in the field the page shows. If the page shows a captcha, ask the user to type it.
3. If the certificate is ready, download the PDF and tell the user where it is saved. If the page says it is pending or rejected, report that and offer `in-bihar-rtps-status` or `in-bihar-rtps-reject-reason`.
4. Do not edit or re-create a certificate. For a verification request, report only what the portal returns.
5. If the page asks for a captcha or OTP, stop and ask the user to type it in the browser themselves.
6. If RTPS Bihar is down, times out or has changed so that the fields below no longer match, do not guess. Tell the user, give the linked official page, and suggest trying again later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short. First line: ready, pending or not found. Then where the file is, or the next action.

## Sources

https://serviceonline.bihar.gov.in/officials/resources/homePage/10/loginEnglish.htm
https://indianmasterminds.com/news/bihar-rtps-portal-applications-disposal-panchayat-232852/
