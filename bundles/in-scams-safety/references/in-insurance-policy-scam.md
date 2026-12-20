---
name: in-insurance-policy-scam
description: Check a bogus insurance or maturity bonus call using IRDAI Bima Bharosa and its agent search (fake policy recovery, IRDAI call, purani policy bonus)
homepage: https://cybercrime.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🛡️",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "scams-safety",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "elders",
        "everyone"
      ],
      "evidence": "https://bimabharosa.irdai.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Insurance and maturity scam call

## When to use

- "Purani policy ka bonus bol raha hai, sahi hai?"
- "IRDAI se call aaya"
- The user describes a caller who asks for a fee to release a policy bonus.

## What you need

What the caller said, the insurer's name, any policy number the user has (show only the last four digits back), and whether money was sent.

## Steps

1. Ask what was promised and what was asked: a processing fee, tax, a new policy purchase or the OTP.
2. State the warning: IRDAI does not sell policies or take money for bonus release, and callers claiming this are not genuine. Tell the user to check the IRDAI page for current public warnings.
3. Open https://bimabharosa.irdai.gov.in in the OpenClaw browser to read the public notices. For an agent or insurer, use the agent search the portal provides, entering the name or licence number as the page asks. If a captcha appears, ask the user to type it.
4. To check a policy, tell the user to contact the insurer on the number on the policy document or its official site, not the caller's number.
5. If the page is down or changed, say so and ask the user to retry later.
6. If money was sent, give 1930 and https://cybercrime.gov.in and offer `in-file-ncrp-complaint`.
7. If the user has a genuine complaint against an insurer, point to the grievance steps on https://bimabharosa.irdai.gov.in.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Keep only the last four digits of any policy number.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short.
First line: matches a known scam pattern or cannot confirm. Then what to check and how.

## Sources

https://bimabharosa.irdai.gov.in
https://cybercrime.gov.in
