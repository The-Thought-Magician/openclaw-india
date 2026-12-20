---
name: in-bihar-lightning-alert
description: Give lightning and thunderstorm warnings in Hindi for a Bihar or Jharkhand block from IMD pages (bijli girna, thunderstorm, mausam).
homepage: https://mausam.imd.gov.in
metadata:
  {
    "openclaw": { "emoji": "⚡", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["farmers", "rural"],
        "evidence": "https://mausam.imd.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Bihar and Jharkhand lightning and weather warnings

## When to use

- "aaj bijli girne ka khatra hai?"
- "Is there a thunderstorm warning in my district today?"

## What you need

The user's district and block, and the state (Bihar or Jharkhand).
If something is missing, ask for it before starting.

## Steps

1. Open https://mausam.imd.gov.in and find the district-wise warning page for the user's state.
2. Read the warning for the user's district: type (thunderstorm, lightning), colour, day and valid time.
3. There is no per-block API, so say the warning is for the district.
4. Give the safety advice in plain words: stay indoors, keep away from trees and open fields, do not shelter under a lone tree.
5. If nothing is listed, say none was found on the page, and suggest checking again later.
6. If the page is down, times out or looks different from these steps, do not guess another address: say so, read what the page shows, and ask the user to try later or check the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or passwords, in memory or files; show only the last four digits back.
Keep only what the user asks you to remember, such as an application number.

## Reply

Answer in the user's language, short.
First line: the key fact (status, amount, due date or eligibility).
Then the next action. If you are unsure of a detail, say to check the official page linked below.

## Sources

https://mausam.imd.gov.in
