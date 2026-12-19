---
name: in-check-scam-sms
description: Read a forwarded SMS and say if it matches scam patterns: fake KYC, bank block, electricity cut, prize, parcel (fraud SMS, KYC update, smishing)
homepage: https://sancharsaathi.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "💬"
    },
    "india": {
      "area": "scams-safety",
      "access": "document",
      "languages": [
        "hi",
        "en",
        "ta",
        "te",
        "bn",
        "mr"
      ],
      "users": [
        "elders",
        "everyone",
        "low-literacy"
      ],
      "evidence": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2223779",
      "checked": "2026-12-19"
    }
  }
---

# Check a suspicious SMS

## When to use

- "Mujhe ye SMS aaya hai, kya ye fraud hai? 'Your SBI account will be blocked'"
- "Is this message real?"
- "Bijli kaatne ka SMS aaya hai, sach hai?"

## What you need

The SMS text or a screenshot, including the sender header (such as a short alphanumeric name or a 10 digit number). Ask for it if missing.

## Steps

1. Read the text and the sender header.
2. Check for scam signs: urgency (account blocked today, power cut tonight), a link or a phone number to call, a request to update KYC, PAN or Aadhaar, a prize or refund, a parcel fee.
3. Look at the header. Banks normally send alerts from a short alphanumeric header, not a 10 digit mobile number. A matching header does not prove it is real, and the TRAI template check is not publicly queryable, so judge by content.
4. Do not open any link in it. For the link use the `in-check-link` skill.
5. Tell the user to check their account or bill through the official app or site they already use, not through the SMS.
6. Offer `in-chakshu-report-suspected-fraud`. Official guidance is at https://sancharsaathi.gov.in.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, in simple words. First line: likely scam, unclear, or looks routine. Then the two signs that decided it. End with "Do not click. Check in your official app."

## Sources

https://sancharsaathi.gov.in
