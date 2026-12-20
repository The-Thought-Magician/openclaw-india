---
name: in-ap-welfare-welfare-calendar
description: Find which AP welfare schemes a household may be eligible for, using Mana Mitra and the Village/Ward Secretariat beneficiary lists (Navasakam, welfare scheme).
homepage: https://vswsonline.ap.gov.in
metadata:
  {
    "openclaw": { "emoji": "📅", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["bpl families", "low-literacy users"],
        "evidence": "https://www.thehansindia.com/andhra-pradesh/mana-mitra-whatsapp-platform-crosses-50-lakh-users-1045599",
        "checked": "2026-12-19",
      },
  }
---

# AP welfare scheme eligibility check

## When to use

- "Naku ye schemes vastayi"
- "Mere parivar ko kaun si yojana milegi?"
- "Which AP welfare schemes am I eligible for?"

## What you need

Household details: district, number of members, ration card type, occupation, age and whether any member is a woman, widow, student or disabled. Ask only what is needed.

## Steps

1. Open the beneficiary list pages at https://vswsonline.ap.gov.in in the OpenClaw browser, or use Mana Mitra WhatsApp 9552300009. The old gsws-nbm host does not resolve.
2. From the user's details, name the schemes to check and for each the official page. State no eligibility rule, amount or date unless the page shows it.
3. Where the portal has a list lookup, enter only the fields it asks for and read whether the household appears.
4. If the household is not listed, tell the user to ask the village or ward secretariat.
5. If a captcha or OTP appears, stop and ask the user to type it; never guess it. If the page is down, times out or looks different from this description, tell the user, share the link, and ask them to check the official page or try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's details after the task.

## Reply

Answer in the user's language, simple words. First line: schemes the household may qualify for, each with a check link. Then the next action.

## Sources

https://vswsonline.ap.gov.in
https://www.thehansindia.com/andhra-pradesh/mana-mitra-whatsapp-platform-crosses-50-lakh-users-1045599
