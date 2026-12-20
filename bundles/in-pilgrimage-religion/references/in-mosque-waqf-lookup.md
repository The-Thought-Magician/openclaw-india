---
name: in-mosque-waqf-lookup
description: Look up a Waqf property record on the central Waqf UMEED portal (Waqf property, Waqf board, mutawalli, WAMSI)
homepage: https://umeed.minorityaffairs.gov.in
metadata:
  {
    "openclaw": { "emoji": "📜", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "browser_login",
        "languages": ["ur", "hi"],
        "users": ["muslims", "mutawallis"],
        "evidence": "https://umeed.minorityaffairs.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Waqf property record lookup

## When to use

- "Waqf property record"
- "Is masjid ki Waqf property ka record dekhna hai"
- "Waqf ki zameen ki details kahan milengi?"

## What you need

The state, district and the name of the property or mosque, or its Waqf registration number if the user has it.

## Steps

1. Open https://umeed.minorityaffairs.gov.in in the OpenClaw browser. The site did not load from the checker's network, so details are unverified. If it does not load, tell the user to check the Ministry of Minority Affairs and their State Waqf Board site.
2. Use the search or property list. Search by state and district, then by name or registration number.
3. Read the listed fields as shown, such as property name, location and status. Do not interpret ownership or give legal opinion.
4. If no record is found, say so and suggest trying alternate spellings, then the State Waqf Board office.
5. If the site asks for a captcha or OTP, stop and ask the user to type it in the browser. If the site is down, slow or looks different from these steps, say so, give the official link and ask the user to check it there. Do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep property records or owner names after the task. Never store Aadhaar, PAN or bank numbers.

## Reply

Answer in the user's language, short, with the key fact first, then the next action. Say which official page you read, and say plainly when a page could not be read or a detail is unverified.

## Sources

https://umeed.minorityaffairs.gov.in
