---
name: in-haryana-birth
description: Apply for or correct a Haryana birth or death certificate on SARAL or CRS, with the user logged in (birth certificate, death certificate, naam sudhar)
homepage: https://crsorgi.gov.in
metadata:
  {
    "openclaw": { "requires": { "config": ["browser.enabled"] }, "emoji": "👶" },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["parents"],
        "evidence": "https://saralharyana.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Haryana birth or death certificate

## When to use

- "birth certificate ka naam theek karna"
- "How do I apply for a birth certificate in Haryana?"
- "Death certificate kaise banwayein?"

## What you need

Whether it is a new registration or a correction, the event date and place, and the existing certificate if there is one. The user logs in themselves.

## Steps

1. Open https://saralharyana.gov.in in the OpenClaw browser. Ask the user to log in themselves; they type the mobile number, password, OTP and captcha.
2. Go to the birth or death registration service. Search the SARAL service list for birth or death registration or correction. Birth and death registration is also available at https://crsorgi.gov.in . The SARAL service was not confirmed when this skill was written, so tell the user which portal you used.
3. If the portal is down or times out, say so, do not retry in a loop, and suggest trying again later.
4. If the page layout or menu names differ from this skill, describe what you see, do not guess, and point the user to the official page in Sources.
5. Read the documents and fields the service asks for, and help fill only what the user provides.
6. For a name correction, read the existing certificate and show what will change before anything is submitted.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep parents' ID numbers or the child's details after the chat.

## Reply

Reply in the user's language, short.
First line: the key fact (status, amount, due date or answer), then the next action.
If something could not be confirmed, say so and link the official page.

## Sources

https://saralharyana.gov.in
https://crsorgi.gov.in
