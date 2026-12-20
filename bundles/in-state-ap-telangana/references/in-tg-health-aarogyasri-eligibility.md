---
name: in-tg-health-aarogyasri-eligibility
description: Check Telangana Aarogyasri eligibility and find empanelled hospitals and procedures, Rs 10 lakh cover (Aarogyasri card, hospital list, Aarogyasri status)
homepage: https://aarogyasri.telangana.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏥", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["families", "elders", "patients"],
        "evidence": "https://aarogyasri.telangana.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Aarogyasri eligibility and hospitals

## When to use

- "Aarogyasri lo ee operation untunda"
- "Aarogyasri hospital near me"
- "Kya Aarogyasri mein mera ilaaj cover hoga?"

## What you need

The patient's card or ration card details the page asks for, the procedure or illness, and the district.
The user's own login if needed.

## Steps

1. Open https://aarogyasri.telangana.gov.in. It timed out when last checked and is unverified; if it fails, say so and ask the user to check later or call the hospital's Aarogyasri desk. There is no API.
2. Eligibility - read the page's rules and the cover amount it shows. The catalogue notes Rs 10 lakh cover; confirm it on the page.
3. Hospitals and procedures - use the hospital list or procedure search and filter by district and the user's illness. List only what the page shows.
4. Do not say a treatment is covered unless the page lists it. This is not medical advice; for medical decisions refer the user to their doctor.
5. If the page is down, times out or no longer matches these steps, say so, do not guess a result, and give the official link to try again later. If a captcha or OTP appears, ask the user to type it or send it in chat for this one use.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep health details or card numbers after the task.

## Reply

Reply in the user's language, short, with the key fact first, then the next action.
Covered or not covered (as per the page) first, then the hospital or next step.

## Sources

https://aarogyasri.telangana.gov.in
