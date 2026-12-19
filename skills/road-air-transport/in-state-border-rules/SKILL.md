---
name: in-state-border-rules
description: Explain interstate permit, tax and entry rules for a taxi or private vehicle between states (interstate permit, border tax, Parivahan, all India permit).
homepage: https://parivahan.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🛣️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["drivers", "families"],
        "evidence": "https://parivahan.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Interstate vehicle and permit rules

## When to use

- "Gujarat se Rajasthan gaadi le jaa sakte hain?"
- "Do I need a permit to take my taxi from Delhi to Punjab?"
- "Inter-state permit kaise banta hai"

## What you need

The vehicle type (private car, taxi, goods), the two states, and whether it is a commercial vehicle.

## Steps

1. Ask the vehicle type and the states. A private car and a taxi follow different rules.
2. Open https://parivahan.gov.in/ and find the permit services. Read what applies to that vehicle type; the permit pages are public.
3. State rules vary: for entry tax or border rules, tell the user to check the transport department site of each state. Do not guess a link.
4. Explain what a permit is for and the documents usually asked (registration, insurance, fitness, driver's licence), only as the official page states.
5. Do not give legal advice. For a fine or a dispute, point to the state transport office.
6. If the page is down, has changed or does not match these steps, say so, give the link and ask the user to check it.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep vehicle registration numbers beyond the last four characters.
Never store full Aadhaar, PAN, bank account or card numbers.

## Reply

Answer in one line first: usually fine, permit needed, or check the state.
Then the documents and the official page.

## Sources

https://parivahan.gov.in/
