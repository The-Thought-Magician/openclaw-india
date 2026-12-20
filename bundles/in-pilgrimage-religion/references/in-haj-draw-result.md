---
name: in-haj-draw-result
description: Check Haj draw result, cover number and waiting list position on the Haj Committee portal (Haj lottery, cover number, waiting list, हज ड्रॉ).
homepage: https://hajcommittee.gov.in
metadata:
  {
    "openclaw": { "emoji": "🎲", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "browser_login",
        "languages": ["ur", "hi", "en"],
        "users": ["muslims", "elders"],
        "evidence": "https://hajcommittee.gov.in/uploads/assets/Haj-2026-Policy.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Haj draw and waiting list status

## When to use

- "Mera Haj lottery me nikla?"
- "Haj waiting list me mera number kya hai?"
- "Check my Haj draw result with cover number"

## What you need

The cover number and any login details the portal asks. The user types them or logs in themselves.

## Steps

1. Open https://hajcommittee.gov.in in the OpenClaw browser and find the section for draw results or application status. The portal details were unverified when this skill was written, because the policy PDF was an unreadable scan.
2. Ask the user for the cover number and enter it only in the field the portal asks for.
3. Read the status as written: selected, waiting list with the position, or not selected, and the next step shown.
4. Do not explain how the draw works beyond what the page says, and do not guess the chances of getting off the waiting list.
5. If a captcha appears, ask the user to type it; do not try to solve it. For OTP, wait for the user.
6. If the page is down, shows an error or looks different from this description, say so, give the link and ask the user to check the official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, passport, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language.
First line: the status in one phrase (selected, waiting at number N, or not selected). Then the next action shown on the page and the payment dates only if the page shows them.

## Sources

https://hajcommittee.gov.in
https://hajcommittee.gov.in/uploads/assets/Haj-2026-Policy.pdf
