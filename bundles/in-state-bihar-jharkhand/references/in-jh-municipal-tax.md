---
name: in-jh-municipal-tax
description: Look up and pay Jharkhand urban holding tax for a municipal body (holding tax Ranchi, nagar nigam, property tax).
homepage: https://jharkhandurban.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏙️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["urban households"],
        "evidence": "https://www.publicservicesmap.in/states/jharkhand",
        "checked": "2026-12-19",
      },
  }
---

# Jharkhand urban holding tax

## When to use

- "holding tax Ranchi"
- "holding tax Ranchi"
- "Mera holding tax kitna baaki hai"

## What you need

The city or urban body, and the holding number or owner name. Ask for them if missing.

## Steps

1. The portal link comes from the state services listing and did not respond when last tested, so it may be moved or down. If it does not open, tell the user and point them to the listing at https://www.publicservicesmap.in/states/jharkhand to find the current official link.
2. Open https://jharkhandurban.gov.in in the OpenClaw browser and find the holding tax or property tax service.
3. Select the urban local body, then search by holding number or owner name.
4. Read the dues, year and any rebate or penalty shown, and tell the user. Do not compute them yourself.
5. If a captcha or OTP appears, ask the user to type it. Before any payment step, show the holding and amount and wait for yes (see Approval). The user completes payment on the gateway.
6. Save the payment receipt to the user's documents folder if offered.
7. If the portal is down, shows a maintenance notice or times out, say so, do not retry in a loop, and ask the user to try later. If the page layout differs from these steps, read what is on screen, tell the user what changed, and follow the on-screen labels.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, passwords or captcha text after the task.

## Reply

Reply in the user's language (Hindi or English), short, with the key fact first, then the next action.

## Sources

https://jharkhandurban.gov.in
https://www.publicservicesmap.in/states/jharkhand
