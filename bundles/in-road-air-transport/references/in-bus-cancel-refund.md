---
name: in-bus-cancel-refund
description: Explain bus cancellation charges and start the cancellation after approval (bus ticket cancel, refund kitna milega, redBus, RTC).
homepage: https://www.redbus.in
metadata:
  {
    "openclaw": { "emoji": "🚌", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["salaried", "students"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2159698",
        "checked": "2026-12-19",
      },
  }
---

# Cancel a bus ticket and compute refund

## When to use

- "Cancel my bus ticket, kitna refund milega"
- "Meri bus cancel karni hai, charges kya lagenge?"
- "How much will I get back if I cancel this RTC ticket?"

## What you need

The bus ticket (SMS, email or screenshot) and which site or app it was booked on.
The user must be signed in to cancel.

## Steps

1. Read the ticket for operator, ticket number, journey date and time, fare and the cancellation policy printed on it.
2. Read the cancellation policy on the ticket or in the booking page after login. The redBus policy page could not be confirmed, so rely on the policy shown on the ticket or in the user's own booking. Do not quote percentages from memory.
3. Work out the refund from the policy using the time left before departure. Show the working and say the booking site's final screen decides the amount.
4. If the user wants to cancel, open the booking in the OpenClaw browser (the operator's site or https://www.redbus.in), find the ticket and open Cancel. Show the refund amount and wait for approval (see Approval).
5. After yes, confirm the cancel. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
6. Note the refund mode and the time the page gives. If the page is down, has changed, or does not show what you need, say so, link the official page and ask the user to check it there. Do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep ticket or payment details after the cancellation. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
First line: refund amount and when it should arrive, as the page says. Then whether the cancel is done.

## Sources

https://www.redbus.in
https://pib.gov.in/PressReleasePage.aspx?PRID=2159698
