---
name: in-cyber-complaint-status
description: Track a cyber crime complaint on the National Cyber Crime Reporting Portal using the acknowledgment number (NCRP, cyber complaint status, 1930)
homepage: https://cybercrime.gov.in/Webform/CitizenStatus.aspx
metadata:
  {
    "openclaw": { "emoji": "🔍", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "legal-police",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["victims"],
        "evidence": "https://cybercrime.gov.in/Webform/CitizenStatus.aspx",
        "checked": "2026-12-19",
      },
  }
---

# Track cyber complaint

## When to use

- "Meri cyber complaint ka status"
- "Check my cybercrime.gov.in complaint"
- "Fraud complaint ka acknowledgement number se status dekho"

## What you need

The acknowledgment number from the SMS or email after reporting, and the registered mobile number. The user must type the OTP and captcha.

## Steps

1. Open the browser on the user's machine at https://cybercrime.gov.in/Webform/CitizenStatus.aspx.
2. Enter the acknowledgment number; the user enters the registered mobile or email details and any OTP or captcha themselves.
3. Read the status shown, such as under process or action taken, the date and any remark. Do not guess what it means beyond the text.
4. If the status shows nothing for long, tell the user to call 1930 for fraud cases or to check the official portal for the next step, and to keep the number safe.
5. If the user has no acknowledgment number, send them to the report skill (`in-cyber-fraud-report`) or to find the SMS or email.
6. If a captcha shows, ask the user to type it, or to send it in chat for this one use; never try to bypass it.
7. If the portal is down or slow, say so, give the link and ask the user to try later. If the page layout has changed, describe what you see and ask the user to confirm before you go on.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Keep only what the user asks you to remember. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first, then the next action. Say plainly that this is an explanation of the official process, not legal advice, and point to a lawyer or the District Legal Services Authority for decisions.

## Sources

https://cybercrime.gov.in/Webform/CitizenStatus.aspx
