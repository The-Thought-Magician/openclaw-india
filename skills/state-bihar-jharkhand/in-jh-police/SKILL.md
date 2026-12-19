---
name: in-jh-police
description: Find Jharkhand FIR status or copy and learn police verification steps on the Jharkhand Police portal (FIR copy, police verification, Ranchi).
homepage: https://jhpolice.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚓", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["everyone", "job seekers"],
        "evidence": "https://www.publicservicesmap.in/states/jharkhand",
        "checked": "2026-12-19",
      },
  }
---

# Jharkhand police FIR, verification and complaint

## When to use

- "FIR copy Jharkhand"
- "police verification Ranchi"
- "FIR copy Jharkhand"
- "police verification Ranchi"
- "Jharkhand me FIR ki copy kaise milegi"

## What you need

For an FIR: the district, police station and FIR number or year. For verification: what it is for (job, passport, tenant) and the application number if one exists.

## Steps

1. Open https://jhpolice.gov.in in the OpenClaw browser and go to citizen services. There is no API.
2. For an FIR copy or status: choose the FIR search option and enter district, police station and FIR number or year as given.
3. For verification: read the service page and explain the steps and documents shown. Do not state fees or timelines from memory.
4. If a captcha or OTP appears, ask the user to type it. Before any submit, show the entries and wait for yes (see Approval).
5. For an emergency or an ongoing crime, tell the user to call 112, the national emergency number, and not to wait for the portal.
6. If the portal is down, shows a maintenance notice or times out, say so, do not retry in a loop, and ask the user to try later. If the page layout differs from these steps, read what is on screen, tell the user what changed, and follow the on-screen labels.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, passwords or captcha text after the task.

## Reply

Reply in the user's language (Hindi or English), short, with the key fact first, then the next action.

## Sources

https://jhpolice.gov.in
https://www.publicservicesmap.in/states/jharkhand
