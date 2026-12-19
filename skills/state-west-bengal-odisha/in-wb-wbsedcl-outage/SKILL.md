---
name: in-wb-wbsedcl-outage
description: Register a power outage or meter complaint with WBSEDCL and track it (power cut, bijli nei, meter complaint, helpline 1912).
homepage: https://www.wbsedcl.in
metadata:
  {
    "openclaw": { "emoji": "🔌", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["bn", "hi", "en"],
        "users": ["households"],
        "evidence": "https://www.wbsedcl.in",
        "checked": "2026-12-19",
      },
  }
---

# Power cut complaint

## When to use

- "amader pare current nei"
- "Hamare ilake mein bijli nahi hai, complaint karo"
- "Register a meter complaint with WBSEDCL"

## What you need

The consumer number, address and landmark, and what is wrong (no supply, low voltage, meter fault). Ask for any that are missing.

## Steps

1. Tell the user the WBSEDCL helpline is 1912, as listed with the source, and that a phone call is the quickest route for an outage.
2. Open https://www.wbsedcl.in in the OpenClaw browser and find the complaint service. There is no public API.
3. Enter the consumer number, the problem and the address from what the user gave.
4. If a captcha or OTP appears, stop and ask the user to enter it. If the site is down, times out or looks different from these steps, say so, do not guess, and send the user to the linked official page to check.
5. After submission, note the complaint number the site shows and give it to the user.
6. To track, return to the complaint status page with that number. If the site is down, tell the user to call 1912.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: the complaint number or what is still needed. Then how to track. Reply in the user's language.

## Sources

https://www.wbsedcl.in
