---
name: in-ap-agri-annadata-sukhibhava
description: Check AP Annadata Sukhibhava and PM-Kisan instalment payment status on the official portals (Annadata Sukhibhava, PM Kisan, farmer payment, dabbulu).
homepage: https://pmkisan.gov.in
metadata:
  {
    "openclaw": { "emoji": "💰", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["farmers"],
        "evidence": "https://annadathasukhibhava.ap.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Annadata Sukhibhava and PM-Kisan payment status

## When to use

- "Annadata Sukhibhava dabbulu vachaya"
- "Mera PM-Kisan ka paisa aaya kya?"
- "Is my Annadata Sukhibhava instalment credited?"

## What you need

The scheme (Annadata Sukhibhava, PM-Kisan or both) and the details the portal asks for. Ask the user to be logged in or to type any sensitive field themselves. Never ask for a full Aadhaar number.

## Steps

1. Open https://annadathasukhibhava.ap.gov.in in the OpenClaw browser. The spelling is "annadathasukhibhava"; "annadatasukhibhava" does not resolve.
2. Use the portal's status or beneficiary option and enter only the fields it asks for.
3. Read the instalment, the credit status and any reason shown for a pending payment.
4. For PM-Kisan, open https://pmkisan.gov.in and use its beneficiary status option the same way.
5. If a captcha or OTP appears, stop and ask the user to type it; never guess it. If the page is down, times out or looks different from this description, tell the user, share the link, and ask them to check the official page or try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's details after the task.

## Reply

Answer in the user's language. First line: scheme, instalment and whether it is credited, pending or rejected. Then the reason shown, then the next action.

## Sources

https://annadathasukhibhava.ap.gov.in
https://pmkisan.gov.in
