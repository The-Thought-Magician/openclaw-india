---
name: in-jh-ration-card
description: Check a Jharkhand ration card, add a member and e-KYC on the Aahar portal (rashan card, naam jodna, PDS entitlement).
homepage: https://aahar.jharkhand.gov.in
metadata:
  {
    "openclaw": { "emoji": "🍚", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["poor households", "rural"],
        "evidence": "https://www.publicservicesmap.in/states/jharkhand",
        "checked": "2026-12-19",
      },
  }
---

# Jharkhand ration card (Ahar) status and e-KYC

## When to use

- "rashan card me naam jodna"
- "rashan card me naam jodna"
- "Check my ration card grain entitlement"

## What you need

The ration card number or the head of family name with district and block. For adding a member: the new member's Aadhaar, birth or marriage proof as the form asks.

## Steps

1. Open https://aahar.jharkhand.gov.in in the OpenClaw browser.
2. To check a card: find the ration card search or status, enter the card number or details and read the members and monthly grain entitlement shown.
3. To add a member or do e-KYC: find the matching service, read the documents list on the page, and tell the user. Aadhaar e-KYC is done by the user at the ration shop or with their own OTP.
4. If a captcha or OTP appears, ask the user to type it. Before any submit, show the entries and wait for yes (see Approval).
5. Do not state grain quantities from memory; read them from the page.
6. If the portal is down, shows a maintenance notice or times out, say so, do not retry in a loop, and ask the user to try later. If the page layout differs from these steps, read what is on screen, tell the user what changed, and follow the on-screen labels.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep member Aadhaar numbers.
Do not keep OTPs, passwords or captcha text after the task.

## Reply

Reply in the user's language (Hindi or English), short, with the key fact first, then the next action.

## Sources

https://aahar.jharkhand.gov.in
https://www.publicservicesmap.in/states/jharkhand
