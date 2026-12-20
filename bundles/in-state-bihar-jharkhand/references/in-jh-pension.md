---
name: in-jh-pension
description: Check Jharkhand old-age, widow and disability pension status on the social security portal (Sarvjan pension, vridha pension, pension kab milega).
homepage: https://sspmis.jharkhand.gov.in
metadata:
  {
    "openclaw": { "emoji": "🧓", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "widows"],
        "evidence": "https://www.publicservicesmap.in/states/jharkhand",
        "checked": "2026-12-19",
      },
  }
---

# Jharkhand pension (Sarvjan) status

## When to use

- "pension kab milega Jharkhand"
- "pension kab milega Jharkhand"
- "Check my widow pension status"

## What you need

The pension application number, or the beneficiary name with district and block. Ask for what is missing.

## Steps

1. The portal link comes from the state services listing and did not respond when last tested, so it may be moved or down. If it does not open, tell the user and point them to the listing at https://www.publicservicesmap.in/states/jharkhand to find the current official link. The entry also mentions JharSewa (https://jharsewa.jharkhand.gov.in/) as a place for related services.
2. Open https://sspmis.jharkhand.gov.in in the OpenClaw browser and find the beneficiary or status search.
3. Search with the application number or the details the user gave. Read the status, last payment month and any remark.
4. If a captcha or OTP appears, ask the user to type it. Before pressing any submit button, show the search details and wait for yes (see Approval).
5. If the pension is stopped or pending, give the reason shown and tell the user to visit the block or the local welfare office; do not guess the cause.
6. If the portal is down, shows a maintenance notice or times out, say so, do not retry in a loop, and ask the user to try later. If the page layout differs from these steps, read what is on screen, tell the user what changed, and follow the on-screen labels.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, passwords or captcha text after the task.

## Reply

Reply in the user's language (Hindi or English), short, with the key fact first, then the next action.

## Sources

https://sspmis.jharkhand.gov.in
https://jharsewa.jharkhand.gov.in/
https://www.publicservicesmap.in/states/jharkhand
