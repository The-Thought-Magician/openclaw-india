---
name: in-disaster-alert-local
description: Explain how to get official NDMA and IMD disaster alerts for your district and what to do, via the Sachet app (disaster alert, Sachet, NDMA, cyclone alert)
homepage: https://sachet.ndma.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🚨" },
    "india":
      {
        "area": "local-environment",
        "access": "guide",
        "languages": ["hi", "en", "or", "bn", "ta", "te"],
        "users": ["everyone", "rural"],
        "evidence": "https://apps.apple.com/app/sachet/id6443882278",
        "checked": "2026-12-19",
      },
  }
---

# Disaster alerts near me

## When to use

- "mere zile me koi alert hai?"
- "cyclone alert Odisha"
- "How do I get flood alerts for my district?"

## What you need

The district and state. If the user has an alert message, SMS or screenshot, ask them to send it.

## Steps

1. There is no open API. The Sachet site says its RSS alerts go only to subscribed agencies, and no terms are stated for others, so do not scrape it.
2. Tell the user to install the Sachet app and set their location; the official page is https://sachet.ndma.gov.in/.
3. If the user sends an alert, read the hazard, area, time, and the instructions, and explain them in plain words.
4. For a cyclone, use `in-cyclone-track`; for an earthquake use `in-earthquake-latest`.
5. Give the national emergency number 112 and point to `in-emergency-numbers` and `in-district-control-room`.
6. If the user is in danger now, tell them to call 112 first.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's location.

## Reply

Answer in the user's language, short, key fact first.
First line: how to get the alert, or what the alert says. Then what to do, step by step.

## Sources

https://sachet.ndma.gov.in/
