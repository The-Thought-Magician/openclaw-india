---
name: in-block-lost-phone-ceir
description: Block a lost or stolen phone by IMEI on CEIR, then check the request or unblock a recovered phone (CEIR, Sanchar Saathi, IMEI block, FIR)
homepage: https://ceir.sancharsaathi.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "📵",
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
        "everyone",
        "students",
        "workers"
      ],
      "evidence": "https://ceir.sancharsaathi.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Block a lost or stolen phone

## When to use

- "Mera phone chori ho gaya, block karo"
- "Lost phone, IMEI block"
- "Phone mil gaya, CEIR se unblock kaise karun?"

## What you need

The phone's IMEI (on the box or the purchase invoice), the mobile number(s) used in it, a copy of the FIR or police complaint, and a working mobile number for OTP. If there is no FIR yet, say the user should file one first.

## Steps

1. Tell the user to lodge a police complaint first and keep the copy, and to ask their mobile operator to block the lost SIM through the operator's official channel.
2. Open https://ceir.sancharsaathi.gov.in in the OpenClaw browser and choose Block Stolen/Lost Mobile.
3. Fill the form from the user's facts: mobile number(s), IMEI of each SIM slot, make and model, date and place of loss, the police complaint number, the uploaded complaint copy, and the owner's details. Read the exact field names on the page.
4. Ask the user to type the OTP and any captcha. Submit only after the approval below.
5. Save the request ID the page shows, and give it to the user.
6. To check status or unblock a recovered phone, use the matching option on the same site with the request ID. Unblock only when the user says the phone is back.
7. If the page is down, has changed, or shows an error, stop, tell the user, and point them to the linked official page to finish by hand.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Keep the request ID only if the user agrees, and never keep the FIR copy.

## Reply

Reply in the user's language. First line: request submitted or not, with the request ID. Then the next steps (SIM block, keep FIR copy). End with how to check status.

## Sources

https://ceir.sancharsaathi.gov.in
