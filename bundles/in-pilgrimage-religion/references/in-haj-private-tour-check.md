---
name: in-haj-private-tour-check
description: Check whether a private Haj tour operator (HGO) is on the official registered list and spot fraud signs (Hajj Group Organiser, fake Haj agent, Haj scam).
homepage: https://hajcommittee.gov.in
metadata:
  {
    "openclaw": { "emoji": "🧾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "browser_login",
        "languages": ["ur", "hi"],
        "users": ["muslims", "elders"],
        "evidence": "https://hajcommittee.gov.in/uploads/assets/Haj-2026-Policy.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Check private Haj operator (HGO)

## When to use

- "Ye Haj operator registered hai?"
- "Is this Haj tour company approved by the government?"
- The user forwards a Haj package quote.

## What you need

The operator's full name, address and registration or HGO number, and the quote if the user has one.

## Steps

1. Open https://hajcommittee.gov.in in the OpenClaw browser and look for the list of registered Hajj Group Organisers (HGOs). The policy PDF was an unreadable scan, so the list was unverified when this skill was written. Ministry of Minority Affairs and MEA pages may also have lists; use only pages linked from official sites.
2. Match the operator's name and registration number against the list. Say match, no match, or list not found. Do not say the operator is genuine from a name match alone.
3. Check the quote for red flags: payment to a personal account, guaranteed Haj seat, no receipt, price far below others, and pressure to pay now.
4. If the user suspects fraud, point to https://cybercrime.gov.in and the Haj Committee office listed on the site, and to inform the bank at once. Do not quote a helpline number from memory.
5. If a captcha appears, ask the user to type it; do not try to solve it.
6. If the page is down, shows an error or looks different from this description, say so, give the link and ask the user to check the official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep operator account numbers after the check. Never store full Aadhaar, PAN, passport, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language.
First line: matched, not matched or list not found, and the red flags seen. Then the next action, for example "Do not pay before confirming with the Haj Committee".

## Sources

https://hajcommittee.gov.in
https://cybercrime.gov.in
