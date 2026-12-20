---
name: in-wb-transport-services
description: Give the West Bengal driving licence and RC appointment steps and document checklist at WB RTOs (driving licence, test slot, RC, Parivahan).
homepage: https://parivahan.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚗", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["bn", "hi", "en"],
        "users": ["drivers", "students"],
        "evidence": "https://transport.wb.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# WB licence and vehicle services

## When to use

- "driving licence test slot"
- "Learner licence ke liye kya documents chahiye?"
- "How do I book a licence test in West Bengal?"

## What you need

The service needed (learner, permanent licence, renewal, RC), the RTO, and the user's Parivahan login for booking.

## Steps

1. Open https://parivahan.gov.in, choose the state West Bengal, and find the service the user needs. The state transport page is https://transport.wb.gov.in.
2. Read the document list and the steps the portal shows for that service. Compare with the user's documents.
3. For a test slot, ask the user to sign in themselves, then pick the RTO and an open slot.
4. If a captcha or OTP appears, stop and ask the user to enter it. If the site is down, times out or looks different from these steps, say so, do not guess, and send the user to the linked official page to check.
5. Do not quote fees from memory; read them from the portal.
6. Show the slot and the details, then book only after the Approval step.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: the service and the slot or the missing document. Then the next step. Reply in the user's language.

## Sources

https://parivahan.gov.in
https://transport.wb.gov.in
