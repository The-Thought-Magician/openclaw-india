---
name: in-mandate-autopay
description: List recurring UPI AutoPay mandates (OTT, SIP, insurance) and guide revoking them (autopay, subscription, mandate cancel, e-mandate)
homepage: https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
metadata:
  {
    "openclaw": { "emoji": "🔁", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "upi-payments",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["salaried", "students"],
        "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
        "checked": "2026-12-19",
      },
  }
---

# Find and cancel UPI AutoPay mandates

## When to use

- "kaun si subscription chal rahi hai"
- "Which subscriptions are charging my UPI every month?"
- "Netflix ka autopay band karna hai"

## What you need

Bank SMS or statement lines for the last few months, or the user's own UPI app open on their phone.
There is no API to list mandates.

## Steps

1. Read the SMS or statement text the user sends. Pick lines that mention mandate, AutoPay, NACH, SI, or repeat debits of the same amount to the same name.
2. List each as: merchant, amount, how often, last date. Mark guesses as guesses.
3. If the user wants to stop one, tell them to open their own UPI app and find the AutoPay or Mandates section (name differs by app), select the mandate and choose revoke or pause. The user does this on their phone.
4. If the user wants you to look in the app on their machine, use the OpenClaw browser only if the app has a web view; never ask for the UPI PIN.
5. If the merchant keeps debiting after revoke, tell the user to complain to the merchant, then to the bank, then use the NPCI page.
6. If the app screen differs from this, say so and ask for a screenshot.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep full account, card, Aadhaar or PAN numbers, UPI IDs or phone numbers from what the user sends; show only the last four digits back.

## Reply

Reply in the user's language. First line: how many recurring charges found and the monthly total. Then the list and how to revoke.

## Sources

https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
