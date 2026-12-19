---
name: in-wb-swasthya-sathi
description: Check Swasthya Sathi card status, covered schemes and which empanelled hospitals cover a treatment (Swasthya Sathi, health card, cashless treatment).
homepage: https://swasthyasathi.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏥", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["bn", "hi", "en"],
        "users": ["elders", "families", "rural"],
        "evidence": "https://cag.gov.in/webroot/uploads/download_audit_report/2023/8.-WB-P&CA-Report-2022-23-(Report-No.-5-of-2025)-06a689b13046090.36951710.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Swasthya Sathi card and hospitals

## When to use

- "Swasthya Sathi card kothay hospital e cholbe?"
- "Mera Swasthya Sathi card active hai kya?"
- "Which hospitals near me accept Swasthya Sathi?"

## What you need

The card number or the Aadhaar or ration number the portal asks for (the user types it), the district and the treatment needed.

## Steps

1. Open https://swasthyasathi.gov.in in the OpenClaw browser.
2. For card status, use the card search and ask the user to enter the Aadhaar or ration number themselves.
3. For hospitals, use the public hospital list pages. Filter by district and the treatment the user named, then list a few matches.
4. Say coverage depends on the scheme and the hospital; tell the user to confirm with the hospital's Swasthya Sathi desk before admission.
5. If a captcha or OTP appears, stop and ask the user to enter it. If the site is down, times out or looks different from these steps, say so, do not guess, and send the user to the linked official page to check.
6. Do not state coverage limits from memory.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: card status or the hospitals that match. Then confirm-with-hospital advice. Reply in the user's language.

## Sources

https://swasthyasathi.gov.in
