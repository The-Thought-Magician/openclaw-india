---
name: in-bihar-labour-card
description: Register and check benefits for Bihar building and construction workers (labour card, majdoor card, BOCW, shramik).
homepage: https://bocw.bihar.gov.in
metadata:
  {
    "openclaw": { "emoji": "👷", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["workers"],
        "evidence": "https://betastate.bihar.gov.in/righttoact.aspx",
        "checked": "2026-12-19",
      },
  }
---

# Bihar labour (construction worker) registration and benefits

## When to use

- "majdoor card banwana hai"
- "labour card ke labh"
- "Labour card ke kya labh hain?"

## What you need

The worker's name, district, work type and the documents the portal asks for (ID, bank passbook, work proof). Show only last four digits of any number.
If something is missing, ask for it before starting.

## Steps

1. Open https://bocw.bihar.gov.in. The linked source did not respond in one check; if it fails say so and ask the user to retry later.
2. Find the worker registration and the benefits sections. Read the listed benefits and eligibility exactly as written.
3. To register or check status: Ask the user to log in on their own machine in the OpenClaw browser; never ask for or store the password. Ask them to type any OTP or captcha themselves.
4. Fill each field the user provides; leave anything unknown blank and ask.
5. For renewal or a rejected card, read the remark and suggest the district labour office listed on the portal.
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

https://bocw.bihar.gov.in
