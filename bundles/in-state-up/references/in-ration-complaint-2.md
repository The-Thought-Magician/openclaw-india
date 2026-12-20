---
name: in-ration-complaint-2
description: Draft and file a UP complaint against a ration dealer for short weight or denial of ration (ration dukandar complaint, kam ration, IGRS).
homepage: https://fcs.up.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📢", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["elders", "low-literacy", "rural", "women"],
        "evidence": "https://fcs.up.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Ration dealer complaint

## When to use

- "dukandar ration kam deta hai, shikayat karni hai"
- "राशन डीलर राशन नहीं दे रहा"
- "Draft a complaint about short weight at my ration shop"

## What you need

Ration card number (last four digits are enough in chat), shop name or location, date of the incident, and what happened: short weight, refusal, overcharging.

## Steps

1. Ask the facts above. Write a short complaint in plain words: who, where, when, what was given versus what the card entitles.
2. If the user wants the entitlement, use the `in-ration-entitle` skill first.
3. Open https://fcs.up.gov.in/ and find the online complaint link. If it does not work, IGRS is the fallback; ask the user to search for the official UP IGRS page, or use a link the user gives.
4. Fill the complaint form with the draft. Show it in full and follow the Approval section before submitting.
5. After submitting, read out the complaint number and tell the user to save it.
6. If a captcha appears, ask the user to type it; never solve it yourself.
7. If an OTP is needed, ask the user to type it or send it in chat for this one use.
8. If the site is down or looks different from these steps, say so, do not guess, and give the linked page so the user can retry later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in simple Hindi or the user's language. First line: the complaint draft or the complaint number. Then what to do if there is no reply.

## Sources

https://fcs.up.gov.in/
