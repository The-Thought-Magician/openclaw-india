---
name: in-od-kalia
description: Check KALIA farmer assistance payment status in Odisha and where the scheme now stands (KALIA, krushak assistance, farmer payment Odisha).
homepage: https://odisha.gov.in
metadata:
  {
    "openclaw": { "emoji": "🌾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["or", "hi", "en"],
        "users": ["farmers"],
        "evidence": "https://odisha.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# KALIA scheme status

## When to use

- "KALIA taka asila ki"
- "KALIA yojana ka paisa aaya kya"
- "Is my KALIA payment received?"

## What you need

Farmer name, mobile or bank account last four digits, and the village.

## Steps

1. Start at https://odisha.gov.in and look for the KALIA or farmer assistance link. The address kalia.odisha.gov.in did not resolve when checked, and the scheme may have been folded into other farmer schemes.
2. If a status search is available, enter only the fields it asks for. If a captcha or OTP appears, ask the user to type it themselves.
3. Read the status and last payment date and amount shown.
4. If the scheme page is missing, say so, and suggest the Krushak Odisha skill or the local agriculture office.
5. If the page is down, times out or looks different from this description, tell the user, give the link and ask them to try later; do not guess values.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep names, ID numbers or application details after the answer unless the user asks for a reminder.

## Reply

Reply in the user's language (Odia, Hindi or English), short.
Say paid, pending or not found first, then the date and amount, then the next action.

## Sources

https://odisha.gov.in
