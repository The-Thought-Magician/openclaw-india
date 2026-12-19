---
name: in-gst-fake-notice-scam
description: Check if a GST, income tax refund or ED notice is real using the portals and the DIN (fake tax notice, IT refund SMS, DIN check, e-proceedings)
homepage: https://www.incometax.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🧾",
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
        "msmes",
        "salaried",
        "shopkeepers"
      ],
      "evidence": "https://www.incometax.gov.in/iec/foportal",
      "checked": "2026-12-19"
    }
  }
---

# Fake GST, income tax or ED notice check

## When to use

- "Income tax refund link aaya hai, asli hai?"
- "GST notice fake?"
- The user forwards a notice PDF, email or SMS from a tax or enforcement office.

## What you need

The notice text or PDF, and the DIN or reference number printed on it. The user must log in themselves if you go to the portal.

## Steps

1. Read the notice: sender, DIN or reference number, date, section, amount, and any link or phone number.
2. Do not open links or call numbers in the notice.
3. For income tax, open https://www.incometax.gov.in/iec/foportal in the OpenClaw browser, find the page for verifying a notice or communication by DIN, and enter the DIN as the page asks. Then check the user's e-proceedings and pending actions after they log in. Ask the user to type OTP and captcha themselves.
4. For GST, open https://www.gst.gov.in, ask the user to log in, and check Notices and Orders for the same notice. Say if it is not there.
5. A notice that demands payment by UPI to a personal account, threatens arrest within hours or comes from a free email address is a scam sign.
6. If the portal is down or has changed, say so and ask the user to try later or ask their CA.
7. Do not give tax advice or a reply to the notice; point to a chartered accountant for that.
8. If the notice is fake, offer https://cybercrime.gov.in and `in-file-ncrp-complaint`.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not store PAN, GSTIN or passwords; show only the last four characters.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short.
First line: verified on the portal, not found or cannot confirm. Then the next action.

## Sources

https://www.incometax.gov.in/iec/foportal
https://www.incometax.gov.in
https://www.gst.gov.in
