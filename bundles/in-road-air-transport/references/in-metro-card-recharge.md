---
name: in-metro-card-recharge
description: Recharge a metro smart card or pass and check balance on the official channel (Delhi Metro card recharge, DMRC, WhatsApp recharge, balance).
homepage: https://www.delhimetrorail.com
metadata:
  {
    "openclaw": { "emoji": "💳", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["salaried", "students"],
        "evidence": "https://theprint.in/india/delhi-metros-whatsapp-based-ticketing-service-now-available-on-all-corridors-dmrc/1791850",
        "checked": "2026-12-19",
      },
  }
---

# Recharge a metro card

## When to use

- "Metro card recharge karna hai"
- "Recharge my Delhi Metro card with 500 rupees"
- "Metro card balance kaise dekhe"

## What you need

The city and metro (Delhi Metro for DMRC), the recharge amount, and the card number printed on the card.
The user pays with their own UPI app.

## Steps

1. Open https://www.delhimetrorail.com and find the smart card recharge and balance pages. DMRC also offers a WhatsApp-based service; the report at https://theprint.in/india/delhi-metros-whatsapp-based-ticketing-service-now-available-on-all-corridors-dmrc/1791850 describes it. Confirm the official number on the DMRC site before the user uses it.
2. For another city's metro, ask which one and open that metro corporation's official site; do not guess its link.
3. Fill in the card number and the amount the user gave. Do not fill anything else.
4. Show the card (last four digits), amount and payee, and wait for the user's yes. The user completes payment in their own UPI app.
5. Recharges may take some time to show on the card; tell the user to tap at a gate or recharge machine to update it.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves.
7. If the page is down, has changed or does not match these steps, say so, give the link and ask the user to check it.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Keep only the last four digits of the card number.
Never store full Aadhaar, PAN, bank account or card numbers.

## Reply

State the result first: recharged, pending or failed, and the amount.
Then the next action, such as tapping the card to update it.
For failed payments, tell them to contact the metro corporation through the official site.

## Sources

https://www.delhimetrorail.com
https://theprint.in/india/delhi-metros-whatsapp-based-ticketing-service-now-available-on-all-corridors-dmrc/1791850
