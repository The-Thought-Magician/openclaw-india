---
name: in-domicile-cert-apply
description: Prepare a UP domicile (niwas) certificate application on e-District with documents (niwas praman patra, domicile, residence certificate).
homepage: https://edistrict.up.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🏡", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["low-literacy", "parents", "rural", "students"],
        "evidence": "https://negd.gov.in/isl/Directory/statedata/163",
        "checked": "2026-12-19",
      },
  }
---

# Domicile (niwas) certificate

## When to use

- "niwas praman patra banwana hai"
- "UP domicile certificate documents"
- "Domicile certificate kitne din mein banta hai?"

## What you need

Applicant's name, father's name, address and years of residence, mobile number, ID and address proof, and school or other residence proof.

## Steps

1. Open https://edistrict.up.gov.in/ in the OpenClaw browser. Ask the user to log in or register with their mobile number and type the OTP themselves.
2. Find the domicile (niwas) certificate service in the service list. If the name or menu has changed, use the portal search or ask the user which service name the page shows.
3. Fill the draft from the user's details: applicant and father's name, permanent address, years of residence, mobile number. Ask for anything missing; never guess a value.
4. Documents the portal may ask for: photo, ID proof, address proof, school record or other residence proof. The exact list can change, so read the list on the page and tell the user to check it.
5. Stop at the review page and show every field. Submit only after the Approval step. Give the user the application number shown after submit.
6. If the portal is down, slow or shows an error, do not retry in a loop. Tell the user to try later or visit the nearest Jan Seva Kendra or the issuing office. If the page has changed so the fields do not match, say so and describe what the page now asks.
7. Do not state the processing time unless the portal shows it; tell the user to check the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or the user's login details, in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or the answer), then the next action.

## Sources

https://edistrict.up.gov.in/
https://negd.gov.in/isl/Directory/statedata/163
