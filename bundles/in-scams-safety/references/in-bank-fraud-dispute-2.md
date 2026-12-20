---
name: in-bank-fraud-dispute-2
description: Draft a letter to your bank for an unauthorised transaction under RBI zero liability rules (fraud dispute, OTP fraud, Ombudsman)
homepage: https://www.rbi.org.in
metadata:
  {
    "openclaw": {
      "emoji": "🏦"
    },
    "india": {
      "area": "scams-safety",
      "access": "document",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "everyone"
      ],
      "evidence": "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11040",
      "checked": "2026-12-19"
    }
  }
---

# Dispute an unauthorised bank transaction

## When to use

- "Bina OTP ke paise kat gaye, bank ko kya likhun"
- "Draft letter to bank for fraud"
- "Mere account se paise bina bataye nikal gaye, zero liability kya hai?"

## What you need

The transaction details from the SMS, app or statement: date, time, amount, reference number, and the last four digits of the account. Also ask when the alert arrived and when the user told the bank. If any is missing, ask.

## Steps

1. Read the SMS, statement or screenshot and pull out the transaction date, time, amount and reference.
2. Ask the three dates: when the transaction happened, when the user saw the alert, and when the user reported it to the bank.
3. Tell the user to report to the bank at once through the bank's official app or website, and to block the card or UPI if still active. The RBI circular linked below ties the customer's liability to how fast the fraud is reported (it names a 3 day window), so ask the user to read it for their account type. For the real support number use the `in-check-fake-customer-care` skill.
4. Draft the letter from the user's facts only: user name, account last four digits, transaction details, the dates above, a statement that the user did not share an OTP, PIN or password (only if the user says so), and a request to reverse the amount, confirm in writing and give a complaint number.
5. Tell the user to send it by the bank's official email or branch and keep the acknowledgement. Do not send anything yourself.
6. If the bank does not resolve it within the time in the circular, tell the user the RBI Ombudsman is the next step, and to start from https://www.rbi.org.in and check the current process there.
7. Do not promise a refund. Say the bank decides after its review.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Do not keep the transaction reference after the draft is done.

## Reply

Reply in the user's language. First line: whether the 3 day window looks met, based on their dates, and a note to confirm it with the circular. Then the draft letter. End with "Send it to the bank today and keep the acknowledgement."

## Sources

https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11040
https://www.rbi.org.in
