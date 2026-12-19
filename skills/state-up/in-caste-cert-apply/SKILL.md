---
name: in-caste-cert-apply
description: Prepare a UP caste (jati) certificate application on e-District with the documents needed (jati praman patra, OBC, SC, ST certificate).
homepage: https://edistrict.up.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📝", "requires": { "config": ["browser.enabled"] } },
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

# Caste certificate application

## When to use

- "jati praman patra online apply"
- "OBC certificate UP"
- "Caste certificate ke liye kya documents lagenge?"

## What you need

Applicant's name, father's name, caste and category, address, mobile number and ID and caste proof such as an older family certificate.

## Steps

1. Open https://edistrict.up.gov.in/ in the OpenClaw browser. Ask the user to log in or register with their mobile number and type the OTP themselves.
2. Find the caste (jati) certificate service in the service list. If the name or menu has changed, use the portal search or ask the user which service name the page shows.
3. Fill the draft from the user's details: applicant and father's name, caste and category, address, mobile number. Ask for anything missing; never guess a value.
4. Documents the portal may ask for: photo, ID proof, address proof, proof of caste such as a family member's certificate or school record. The exact list can change, so read the list on the page and tell the user to check it.
5. Stop at the review page and show every field. Submit only after the Approval step. Give the user the application number shown after submit.
6. If the portal is down, slow or shows an error, do not retry in a loop. Tell the user to try later or visit the nearest Jan Seva Kendra or the issuing office. If the page has changed so the fields do not match, say so and describe what the page now asks.
7. Say that the certificate is issued by the revenue office after checking; tell the user to use the application number to track it (see in-cert-status-3).

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or the user's login details, in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or the answer), then the next action.

## Sources

https://edistrict.up.gov.in/
https://negd.gov.in/isl/Directory/statedata/163
