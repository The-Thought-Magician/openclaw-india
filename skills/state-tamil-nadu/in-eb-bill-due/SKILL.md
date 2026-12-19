---
name: in-eb-bill-due
description: Fetch the current TNPDCL electricity bill by service connection number and remind before the due date (EB bill due date, TNEB bill status).
homepage: https://www.tnebltd.gov.in/BillStatus/billstatus.xhtml
metadata:
  {
    "openclaw": { "emoji": "💡", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-tamil-nadu",
        "access": "browser_login",
        "languages": ["ta", "en"],
        "users": ["households"],
        "evidence": "https://www.dtnext.in/explainer/dt-next-guide-high-eb-bill-power-cut-heres-your-complete-guide-to-tnpdcl-services-complaints-and-bill-payment",
        "checked": "2026-12-19",
      },
  }
---

# EB bill due and lookup

## When to use

- "EB bill due date enna"
- "மின் கட்டணம் எப்போது கட்டணும்"
- "EB bill due date enna? மின் கட்டணம் எப்போது கட்டணும்?"
- The user sends a document or screenshot about this task.

## What you need

The 12-digit service connection number and the registered mobile number.
If something is missing, ask for it before starting.

## Steps

1. Open https://www.tnebltd.gov.in/BillStatus/billstatus.xhtml in the OpenClaw browser. No login, no API.
2. Enter the service connection number and the registered mobile. The page shows a captcha: ask the user to type it.
3. Read the amount, bill date and due date. If the page shows nothing, say so and ask the user to check the number.
4. Offer a reminder two days before the due date. Create it only after the user says yes.
5. If a captcha or OTP appears, stop and ask the user to type it; never guess or bypass it.
6. If the page is down, slow or looks different from these steps, tell the user, give the link and ask them to try later or visit the local office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, passwords or document photos after the task.

## Reply

Reply in the user's language (Tamil, English or Tanglish), short.
Put the key fact first (status, amount, due date or answer), then the next action.
If you could not confirm something on the official page, say so and give the link.

## Sources

https://www.tnebltd.gov.in/BillStatus/billstatus.xhtml
https://www.dtnext.in/explainer/dt-next-guide-high-eb-bill-power-cut-heres-your-complete-guide-to-tnpdcl-services-complaints-and-bill-payment
