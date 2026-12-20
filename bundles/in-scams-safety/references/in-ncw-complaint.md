---
name: in-ncw-complaint
description: File a complaint with the National Commission for Women online, with fallback options if the page fails (NCW complaint, mahila aayog, women harassment)
homepage: https://ncw.nic.in
metadata:
  {
    "openclaw": {
      "emoji": "⚖️",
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
        "women"
      ],
      "evidence": "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/oct/doc2025108661001.pdf",
      "checked": "2026-12-19"
    }
  }
---

# File a complaint with the NCW

## When to use

- "NCW mein shikayat karni hai"
- "Complaint to women commission"
- The user describes harassment and wants to report it to the Commission.

## What you need

The user's name and contact, a clear description of the incident with dates and places, the accused's details if known, and any evidence.
The user may be in danger; ask first whether they are safe.

## Steps

1. Ask if the user is in immediate danger. If yes, tell them to call the emergency number 112 first.
2. Open https://ncwapps.nic.in/frmRegisterComplaint.aspx in the OpenClaw browser. When this entry was checked, the page returned an HTTP 500 error and was unverified; if it fails, do not retry more than twice.
3. If it fails, tell the user the fallbacks listed for this skill: the NCW WhatsApp number 7217735372 and the NCW site https://ncw.nic.in. Tell the user to check the site for the current complaint options.
4. If the form loads, fill the fields from the facts the user gave, and leave any blank rather than guessing. Ask the user to type captcha and OTP themselves.
5. Show the filled form and wait for the Approval step before submit.
6. After submit, read back the complaint number if shown and tell the user to save it.
7. Say that NCW takes up some matters and may refer others to police; do not promise any outcome. Offer `in-fir-draft-police` for a police complaint.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the incident details, names of the accused or evidence after the chat.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short.
Reply gently and short. First line: whether the form worked or the fallback to use. Then the next step.

## Sources

https://ncwapps.nic.in/frmRegisterComplaint.aspx
https://ncw.nic.in
