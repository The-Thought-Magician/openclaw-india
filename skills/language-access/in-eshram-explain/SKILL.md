---
name: in-eshram-explain
description: Explain e-Shram card benefits and registration steps in the user's language (e-Shram card, unorganised workers, UAN, labour card)
homepage: https://eshram.gov.in
metadata:
  {
    "openclaw": { "emoji": "🧰", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "language-access",
        "access": "browser_login",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["unorganised workers"],
        "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai",
        "checked": "2026-12-19",
      },
  }
---

# e-Shram and labour benefits in my language

## When to use

- "e-Shram card kaise banega"
- "What benefits does an e-Shram card give?"
- "இ-ஷ்ரம் அட்டை எப்படி பெறுவது?"

## What you need

The user's question, and for a status check, the user's own login on https://eshram.gov.in. Ask the user to enter the Aadhaar OTP themselves.

## Steps

1. Open https://eshram.gov.in with web_fetch or the OpenClaw browser and read the registration and benefits pages. Explain what they say in the user's language. Do not state benefits, age limits or amounts from memory.
2. Explain the process the page shows: who can register, what to keep ready and where to register (the portal or a CSC), as the page states.
3. If the user wants to check their own card or details, open the login on https://eshram.gov.in. The user types the Aadhaar number and OTP themselves. Stop and wait. There is no public API.
4. If the site is down, the layout changed or the OTP does not arrive, say so and tell the user to try later or visit a CSC.
5. Do not fill or submit a registration for the user. Explain only, unless the user asks you to read what is on their screen.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never keep the Aadhaar number or OTP. Show only the last four digits of any ID back.

## Reply

Reply in the user's language (ask which one if unclear), short and plain. Put the key fact first, then the next action.
Say first whether the user can register and what is needed. Then the steps.

## Sources

https://eshram.gov.in
