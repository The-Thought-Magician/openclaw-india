---
name: in-cert-in-incident-business
description: Report ransomware or a hacked website of a small business to CERT-In (cyber incident report, hacked site, ransomware)
homepage: https://www.cert-in.org.in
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
        "en",
        "hi"
      ],
      "users": [
        "msmes",
        "shopkeepers"
      ],
      "evidence": "https://www.cert-in.org.in",
      "checked": "2026-12-19"
    }
  }
---

# Report a cyber incident to CERT-In

## When to use

- "Meri website hack ho gayi"
- "Ransomware at shop"
- "Hamari dukaan ke computer lock ho gaye, kahan report karun?"

## What you need

What happened, when it was noticed, which systems are affected (website, billing PC, mail), screenshots of any ransom note or defaced page, and the business contact details. Ask for what is missing.

## Steps

1. Ask the user to disconnect affected machines from the network and to keep logs and screenshots. Do not tell them to delete anything.
2. Write a short incident summary: business name, contact person, date and time noticed, systems hit, what the user sees, and what has been done.
3. Open https://www.cert-in.org.in in the OpenClaw browser and find the incident reporting form. Fill it from the summary, matching the page's own field names.
4. If the form cannot be used, draft an email for incident@cert-in.org.in with the same summary, and let the user send it themselves.
5. Do not pay a ransom or contact the attacker on the user's behalf. If money was lost to fraud, point the user to their bank first.
6. If a captcha appears, ask the user to solve it. If the page is down, has changed, or shows an error, stop, tell the user, and point them to the linked official page to finish by hand.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Do not keep logs or screenshots after the report.

## Reply

Reply in the user's language. First line: whether the report was filed or only drafted. Then the summary sent. End with what to keep as evidence.

## Sources

https://www.cert-in.org.in
