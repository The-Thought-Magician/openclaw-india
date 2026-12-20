---
name: in-od-municipal-tax
description: Check and pay Odisha urban holding tax and water bill in Bhubaneswar and other ULBs (holding tax, BMC, water bill, ULB Odisha).
homepage: https://www.bmc.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏛️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["or", "hi", "en"],
        "users": ["property owners"],
        "evidence": "https://bmc.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Odisha urban holding tax and water bill

## When to use

- "holding tax pay"
- "Bhubaneswar ka holding tax kitna baaki hai"
- "Check my BMC water bill"

## What you need

Holding number or consumer number, and the ULB or ward.

## Steps

1. For Bhubaneswar open https://www.bmc.gov.in in the OpenClaw browser and find the property tax or water bill link. The older odishaurban.gov.in did not resolve. For other ULBs use the link on that ULB's own official site.
2. Enter the holding or consumer number. If a captcha or OTP appears, ask the user to type it themselves.
3. Read owner name, period, amount due, penalty and due date.
4. If the user wants to pay, show the amount and details and stop. The payment needs the approval step below.
5. If no record is found, check the number and ward; if still missing, point to the ULB office.
6. If the page is down, times out or looks different from this description, tell the user, give the link and ask them to try later; do not guess values.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep names, ID numbers or application details after the answer unless the user asks for a reminder.

## Reply

Reply in the user's language (Odia, Hindi or English), short.
Amount due and due date first, then penalty, then the next action.

## Sources

https://www.bmc.gov.in
https://bmc.gov.in
