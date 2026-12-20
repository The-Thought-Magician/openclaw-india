---
name: in-tg-agri-paddy-procurement
description: Find a Telangana paddy purchase centre and check payment for sold paddy on the Civil Supplies portal (dhaanyam kolugolu, paddy payment, IKP centre).
homepage: https://civilsupplies.telangana.gov.in
metadata:
  {
    "openclaw": { "emoji": "🌾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["farmers"],
        "evidence": "https://civilsupplies.telangana.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Telangana paddy procurement centre and payment

## When to use

- "Dhaanyam kolugolu kendram ekkada"
- "paddy payment status"
- "Mera dhaan ka paisa kab aayega?"

## What you need

Village, mandal and district for a centre; for payment, the farmer's details the portal asks for. Ask for any that is missing.

## Steps

1. Open https://civilsupplies.telangana.gov.in in the OpenClaw browser and find the paddy procurement section. There is no open API.
2. For a centre, search by district, mandal and village and read the centre name and any contact shown.
3. For payment, enter only the fields the page asks for and read the quantity, amount and payment status.
4. Do not state a support price, bonus or date from memory.
5. If a captcha or OTP appears, stop and ask the user to type it; never guess it. If the page is down, times out or looks different from this description, tell the user, share the link, and ask them to check the official page or try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's details after the task.

## Reply

Answer in the user's language. First line: the nearest centre, or the payment status. Then amounts and the next action.

## Sources

https://civilsupplies.telangana.gov.in
