---
name: in-prepare-financial-fraud-complaint
description: Collect transaction IDs, UTR, amounts, times and screenshots into a checklist for an NCRP cyber fraud complaint (NCRP, cybercrime.gov.in, UPI fraud)
homepage: https://cybercrime.gov.in
metadata:
  {
    "openclaw": { "emoji": "🧾" },
    "india":
      {
        "area": "scams-safety",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://scroll.in/latest/1080247/over-38-lakh-cyber-fraud-complaints-since-2021-most-from-up-maharashtra-centre",
        "checked": "2026-12-19",
      },
  }
---

# Prepare a financial fraud complaint

## When to use

- "Fraud complaint ke liye details ready kar do"
- "Help me file a cyber complaint"
- "Mere saare transaction details ek jagah likh do"

## What you need

Screenshots of bank or UPI app debit messages, SMS alerts, chats and call logs, or the user's own description of what happened.

## Steps

1. If money was lost in the last few hours, first tell the user to call 1930 and read the `in-report-1930-guide` skill. Speed matters more than a perfect checklist.
2. Read each screenshot or statement the user sends. Extract: date and time, amount, transaction ID or UTR, the user's bank and last four digits of the account, the receiver's name, UPI ID or account, and the platform used.
3. Collect the fraudster details: phone numbers, WhatsApp or Telegram handles, website or app links, email, and a short timeline of what they said.
4. Arrange the facts to match the fields of https://cybercrime.gov.in under 'Report Other Cyber Crime' and 'Report Financial Fraud'. Do not guess the field labels; tell the user to follow the live form.
5. List missing items and ask for them: bank statement page, the SMS, the chat screenshot, the number of any earlier complaint.
6. Write a plain 5 to 8 line incident summary the user can paste into the description box.
7. The user files the complaint themselves on the portal and types any OTP. You do not log in or submit. Remind them to note the acknowledgement number; the `in-track-ncrp-complaint` skill can explain tracking.

## Privacy

Do not keep full account or card numbers; show last four digits only. Do not store screenshots after the checklist is done.
Never store full Aadhaar, PAN, bank account or card numbers, OTPs or PINs in memory or files; show only the last four digits back.

## Reply

Give the checklist in a short table or list: field, value, missing items. Then say the next action.
Reply in the user's language (Hindi, Hinglish or English), short, with the key fact first, then the next action.

## Sources

https://cybercrime.gov.in
https://scroll.in/latest/1080247/over-38-lakh-cyber-fraud-complaints-since-2021-most-from-up-maharashtra-centre
