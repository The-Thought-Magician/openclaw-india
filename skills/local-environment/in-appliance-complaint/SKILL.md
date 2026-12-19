---
name: in-appliance-complaint
description: Draft a complaint against a brand for a faulty appliance or unrepaired service and escalate it (washing machine repair, warranty, consumer complaint, 1915)
homepage: https://e-jagriti.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🔧", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "local-environment",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["households", "consumers"],
        "evidence": "https://consumerhelpline.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Appliance service complaint

## When to use

- "washing machine repair nahi kar rahe"
- "My fridge is under warranty but the company keeps delaying the repair"
- "Brand ko complaint kaise likhun?"

## What you need

Brand, product and model, purchase date and bill, warranty card, dates and ticket numbers of earlier service calls, and what the user wants (repair, replacement, refund).
The user must be signed in to the National Consumer Helpline (NCH) in the OpenClaw browser.

## Steps

1. Ask for the missing details above and write a short complaint: what broke, when, each service call, and the remedy wanted.
2. First ask the user to raise a ticket with the brand customer care listed on the brand's own website and note the ticket number.
3. If unresolved, open https://consumerhelpline.gov.in/ in the browser. Ask the user to sign in (OTP or captcha typed by the user).
4. Open the complaint registration page, pick the sector and company, paste the complaint text and attach the bill and warranty card. Do not guess the sector; ask if unsure.
5. After submitting, note the docket number and tell the user NCH forwards it to the company. Tracking is on the same site, and 1915 is the NCH helpline.
6. If the company does not resolve it, offer the consumer case route: use the `in-consumer-court-repair-case` skill (e-Jagriti, https://e-jagriti.gov.in/).
7. If the site is down or the form has changed, give the complaint text for the user to file, and link the page to check. Note that e-Daakhil (edaakhil.nic.in) was unreachable and e-Jagriti replaces it.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the bill or phone numbers after the complaint is drafted.

## Reply

Answer in the user's language, short, key fact first.
Say whether the complaint is drafted or filed, give the docket number if filed, then the next step.

## Sources

https://consumerhelpline.gov.in/
https://e-jagriti.gov.in/
