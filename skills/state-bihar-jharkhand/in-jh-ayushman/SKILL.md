---
name: in-jh-ayushman
description: Check Jharkhand Ayushman Bharat and state health card status, listed hospitals and claim help (Ayushman card Jharkhand, PMJAY, Sarvajan).
homepage: https://abpmjay.jharkhand.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏥", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "poor-households"],
        "evidence": "https://www.publicservicesmap.in/states/jharkhand",
        "checked": "2026-12-19",
      },
  }
---

# Jharkhand Ayushman / Mukhyamantri Sarvajan health

## When to use

- "Ayushman card Jharkhand"
- "Ayushman card me mera naam hai ya nahi"
- "Which hospitals take Ayushman in Ranchi?"

## What you need

The family head's name, district and the card or ration card number if known. Aadhaar is typed by the user in the browser if the page asks.

## Steps

1. Open https://abpmjay.jharkhand.gov.in in the browser. It did not respond when last checked; if it fails, tell the user and retry later.
2. Use the beneficiary or card status search the page offers. Enter the details it asks for and read the result: eligible, card issued or not.
3. For hospitals, use the hospital list link if the page has one and filter by district.
4. For a claim problem, explain the official route shown on the page and tell the user to contact the hospital's Ayushman help desk. Give no medical advice.
5. If the page asks for a captcha or OTP, stop and ask the user to type it in the browser themselves.
6. If the health portal is down, times out or has changed so that the fields below no longer match, do not guess. Tell the user, give the linked official page, and suggest trying again later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short. First line: card status. Then the next action, such as the nearest listed hospital or the help desk.

## Sources

https://abpmjay.jharkhand.gov.in
https://www.publicservicesmap.in/states/jharkhand
