---
name: in-upi-npci-escalate
description: Escalate a UPI or bank complaint step by step: app, bank, NPCI, RBI Integrated Ombudsman (bank sun nahi raha, RBI CMS, 14448).
homepage: https://cms.rbi.org.in
metadata:
  {
    "openclaw": { "emoji": "🏛️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "upi-payments",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://www.rbi.org.in/scripts/FS_FAQs.aspx?Id=153",
        "checked": "2026-12-19",
      },
  }
---

# Escalate to NPCI / Ombudsman

## When to use

- "bank sun nahi raha, ab kya karu"
- "How do I file a complaint with the RBI ombudsman?"
- "UPI refund nahi mila, ombudsman me shikayat kaise karein"

## What you need

What happened, the dates, the amount, the bank's complaint reference number, and the bank's reply or silence. The user must log in to the RBI CMS portal themselves.

## Steps

1. Ask what the complaint is about and whether the user has already complained to the bank or app. Ask for the reference number and date.
2. Explain the order: first complain to the bank or app and keep the reference number. For UPI payments the NPCI dispute page is also available: https://www.npci.org.in/what-we-do/upi/dispute-redressal-mechanism.
3. Tell the user the RBI route opens if the bank has not replied within 30 days or the reply is not satisfactory, and the complaint must be made within 90 days, as the RBI FAQ says. The service is free, in Hindi and English, and the helpline is 14448. Check the RBI FAQ below if the user doubts any of this.
4. Open https://cms.rbi.org.in with the OpenClaw browser. If the page is down or has changed, say so and give the FAQ link, and stop.
5. The user logs in and does any captcha or OTP themselves. Then open the complaint form and fill the fields from the details the user confirmed. Leave any field blank that the user has not given.
6. Before submitting, show the full text and the attachments and wait for the user's yes. The user presses submit. Give back the complaint number the portal shows.
7. Also cover non-UPI bank complaints the same way: the bank first, then the ombudsman.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Never ask for or keep a UPI PIN, card PIN, CVV or OTP.
Do not keep the RBI portal login details.

## Reply

Reply in the user's language, short. Put the key fact first, then the next action.

## Sources

https://cms.rbi.org.in
https://www.rbi.org.in/scripts/FS_FAQs.aspx?Id=153
https://www.npci.org.in/what-we-do/upi/dispute-redressal-mechanism
