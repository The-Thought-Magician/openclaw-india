---
name: in-haryana-challan
description: Check traffic challans for a Haryana or Gurugram vehicle on the Parivahan e-challan portal with the user, and explain them (challan, e-challan, gaadi)
homepage: https://echallan.parivahan.gov.in
metadata:
  {
    "openclaw": { "requires": { "config": ["browser.enabled"] }, "emoji": "🚦" },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["drivers"],
        "evidence": "https://parivahan.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Haryana challan check

## When to use

- "gaadi ka challan"
- "Check if my car has any pending challan in Gurugram"
- "Mere challan ka status batao"

## What you need

The vehicle number or challan number, and the user to type the captcha and any OTP. Parivahan has no public API for individuals.

## Steps

1. Open https://echallan.parivahan.gov.in in the OpenClaw browser. Ask the user to log in themselves; they type the mobile number, password, OTP and captcha.
2. Go to the "Check challan status" option. Enter the vehicle number or challan number the user gave, and ask the user to type the captcha. Read each challan: number, date, place, offence and amount.
3. If the portal is down or times out, say so, do not retry in a loop, and suggest trying again later.
4. If the page layout or menu names differ from this skill, describe what you see, do not guess, and point the user to the official page in Sources.
5. Explain what the challan lists. Do not state fine amounts or legal consequences from memory; point to the notice on the page.
6. Paying or contesting a challan is done by the user on the portal; follow the Approval section before any submit.
7. Gurugram or Haryana police may also publish challans on their own sites; no source was confirmed here, so do not name one.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Show only the last four characters of the vehicle number back.

## Reply

Reply in the user's language, short.
First line: the key fact (status, amount, due date or answer), then the next action.
If something could not be confirmed, say so and link the official page.

## Sources

https://parivahan.gov.in
https://echallan.parivahan.gov.in
