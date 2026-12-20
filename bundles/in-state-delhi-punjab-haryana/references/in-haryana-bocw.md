---
name: in-haryana-bocw
description: Guide Haryana construction worker welfare board registration and benefits on the Haryana Labour portal, with the user logged in (labour card, BOCW, mazdoor)
homepage: https://hrylabour.gov.in
metadata:
  {
    "openclaw": { "requires": { "config": ["browser.enabled"] }, "emoji": "👷" },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["workers"],
        "evidence": "https://hrylabour.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Haryana construction worker registration

## When to use

- "labour card Haryana"
- "Construction worker registration Haryana kaise karein?"
- "Mazdoor card ke benefits kya hain?"

## What you need

Whether the user wants registration, renewal or benefit status, and their mobile number. The user logs in themselves. The BOCW page was not opened when this skill was written.

## Steps

1. Open https://hrylabour.gov.in in the OpenClaw browser. Ask the user to log in themselves; they type the mobile number, password, OTP and captcha.
2. Go to the construction worker (BOCW) welfare board section. Read the eligibility, documents, fees and benefits listed there. Do not state eligibility, work-days rules or benefit amounts from memory.
3. If the portal is down or times out, say so, do not retry in a loop, and suggest trying again later.
4. If the page layout or menu names differ from this skill, describe what you see, do not guess, and point the user to the official page in Sources.
5. Give the user a checklist of the documents the page lists. Help fill only the fields the user gives you.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep Aadhaar, bank account or employer details after the chat.

## Reply

Reply in the user's language, short.
First line: the key fact (status, amount, due date or answer), then the next action.
If something could not be confirmed, say so and link the official page.

## Sources

https://hrylabour.gov.in
