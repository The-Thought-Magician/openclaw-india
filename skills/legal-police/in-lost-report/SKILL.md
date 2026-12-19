---
name: in-lost-report
description: File a lost article or document report with the police for a phone, Aadhaar, ID or certificate (lost report, gum ho gaya, lost certificate)
homepage: https://delhipolice.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "📝",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "legal-police",
      "access": "browser_login",
      "languages": [
        "en",
        "hi"
      ],
      "users": [
        "everyone",
        "students",
        "travellers"
      ],
      "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2238788",
      "checked": "2026-12-19"
    }
  }
---

# Lost article/document report

## When to use

- "Mera Aadhar gum ho gaya, lost report banao"
- "I lost my driving licence, how do I file a lost report?"
- "Passport kho gaya, kya karna hoga?"

## What you need

The state and city, what was lost, when and where, and the user's name, address and phone.
The last four digits of the document number are enough.

## Steps

1. Ask what was lost, when and where, and the user's state. The online lost report page differs by state.
2. For Delhi, open https://delhipolice.gov.in/ in the OpenClaw browser and look for the lost report service. For other states, ask the user to open their state police citizen portal; do not guess the address. The Maharashtra address pol.maharashtra.gov.in did not resolve in the last check and is unverified.
3. Fill the form with the details the user confirmed: name, address, item, date and place of loss.
4. If a captcha or OTP appears, ask the user to enter it. If the portal is down or has changed, tell the user to go to the nearest police station with an application.
5. Save the acknowledgment number and tell the user to download the copy.
6. Say what the report is for: duplicate document, insurance or a bank. For a lost phone also block it with `in-lost-phone-block-2`. For a lost Aadhaar or passport, name the issuing authority's official site for the duplicate; ask the user to check it, and do not invent a link.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep document numbers or photographs. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language. First line: report filed with the reference number, or not filed. Then the next step for a duplicate document.

## Sources

https://delhipolice.gov.in/
https://pib.gov.in/PressReleasePage.aspx?PRID=2238788
