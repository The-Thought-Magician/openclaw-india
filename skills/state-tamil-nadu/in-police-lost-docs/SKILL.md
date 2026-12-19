---
name: in-police-lost-docs
description: Report a lost document or mobile phone through Tamil Nadu Police online (lost certificate, phone poiduchu, lost mobile, CSR).
homepage: https://eservices.tnpolice.gov.in
metadata:
  {
    "openclaw": { "emoji": "📱", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-tamil-nadu",
        "access": "browser_login",
        "languages": ["ta", "en"],
        "users": ["everyone"],
        "evidence": "https://eservices.tnpolice.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Lost document or mobile report

## When to use

- "Phone poiduchu"
- "என் ஆவணம் தொலைந்துவிட்டது எப்படி புகார் செய்வது"
- "I lost my phone in Chennai, how do I report it?"

## What you need

What was lost, the date, time and place, the phone's IMEI if it is a phone, and the user's login on the portal.

## Steps

1. Open https://eservices.tnpolice.gov.in in the OpenClaw browser. If the page does not load, is down, or looks different from this description, tell the user, share the link, and ask them to check the official page later; do not guess its contents. Find the lost document report (CSR) service. Login is needed.
2. Ask the user to log in themselves. If a captcha appears, ask the user to type it themselves. If an OTP is sent to the user's phone, ask the user to type it or send it in chat for this one use; never reuse it.
3. Fill: item type, details, date, place and the user's contact from what they told you. Do not guess an IMEI; ask the user to read it from the box or invoice.
4. Show the full report. Submit only after approval.
5. Read the acknowledgement number and give it. Tell the user to keep it, since banks and offices may ask for it.
6. For a stolen phone or a crime in progress, tell the user to call 112 or go to the police station.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, captcha text or uploaded document contents after the task.

## Reply

Reply in Tamil or English as the user writes. First line: the acknowledgement number or that the report is not yet filed. Then the next action.

## Sources

https://eservices.tnpolice.gov.in
