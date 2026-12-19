---
name: in-fraud-bank-lookup
description: Report a suspected fraud call, SMS or WhatsApp number to DoT Chakshu on Sanchar Saathi (Chakshu, suspected fraud, spam call, ye number fraud to nahi)
homepage: https://sancharsaathi.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🔍",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "upi-payments",
      "access": "browser_login",
      "languages": [
        "hi"
      ],
      "users": [
        "everyone"
      ],
      "evidence": "https://www.freepressjournal.in/tech/india-reports-805-crore-upi-fraud-till-nov-fy26-amid-rising-digital-payments",
      "checked": "2026-12-19"
    }
  }
---

# Report a suspect call or SMS to Chakshu

## When to use

- "Ye number fraud to nahi? Report kaise karun?"
- "Mujhe KYC wala SMS aaya, Chakshu pe daalna hai"
- "Report this suspicious WhatsApp number to Chakshu"

## What you need

The suspect number or sender id, the date and time, the type (call, SMS or WhatsApp) and the text or screenshot.
The user submits the report themselves.

## Steps

1. Ask for the number, the medium, the date and a screenshot or the SMS text. If money was lost, send the user to `in-fraud-1930-steps` first.
2. Open https://sancharsaathi.gov.in in the OpenClaw browser and find the Chakshu option for reporting suspected fraud communication. Check the page for the current menu names.
3. Fill the category, the suspect number, the date, and a short description of what the message asked for. The user types any OTP and captcha.
4. Stop before submit. Show every field and wait for the user's yes.
5. Note that Sanchar Saathi does not look up UPI IDs or bank accounts. For a payee UPI ID, the route is the bank and https://cybercrime.gov.in.
6. If the page is down or has changed, say so and tell the user to retry later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the suspect's number, screenshots or the user's OTP after the task.

## Reply

Reply in the user's language, short.
First line: reported or not reported. Then a reminder not to click links or share OTPs.

## Sources

https://sancharsaathi.gov.in
https://www.freepressjournal.in/tech/india-reports-805-crore-upi-fraud-till-nov-fy26-amid-rising-digital-payments
