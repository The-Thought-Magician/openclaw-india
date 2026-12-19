---
name: in-tg-agri-rythu-bharosa-status
description: Check whether a Telangana Rythu Bharosa or Rythu Bandhu instalment is credited, by pattadar passbook (Rythu Bharosa, Rythu Bandhu, payment status).
homepage: https://rythubharosa.telangana.gov.in
metadata:
  {
    "openclaw": { "emoji": "🧑‍🌾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["farmers"],
        "evidence": "https://rythubharosa.telangana.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Telangana Rythu Bharosa payment status

## When to use

- "Rythu Bharosa money vachinda"
- "Rythu Bandhu status"
- "Mera Rythu Bharosa paisa aaya kya?"

## What you need

The pattadar passbook number or the details the portal asks for. Never ask for a full Aadhaar number.

## Steps

1. Open https://rythubharosa.telangana.gov.in in the OpenClaw browser. It replaces rythubandhu.telangana.gov.in, which does not resolve.
2. Use the status option with the passbook number, entering only the fields the page asks for.
3. Read the season, amount and credit status, and any reason for non-payment.
4. If the farmer is not found, tell them to meet the agriculture extension officer.
5. If a captcha or OTP appears, stop and ask the user to type it; never guess it. If the page is down, times out or looks different from this description, tell the user, share the link, and ask them to check the official page or try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's details after the task.

## Reply

Answer in the user's language. First line: credited or not, with season and amount. Then the reason shown and the next action.

## Sources

https://rythubharosa.telangana.gov.in
