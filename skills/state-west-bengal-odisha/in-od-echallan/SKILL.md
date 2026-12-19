---
name: in-od-echallan
description: Look up e-challans for a vehicle in Odisha and explain what they mean (echallan, traffic fine, challan check, Odisha transport).
homepage: https://echallan.parivahan.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚦", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["or", "hi", "en"],
        "users": ["drivers"],
        "evidence": "https://odishatransport.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Odisha e-challan lookup

## When to use

- "challan check"
- "Meri gaadi pe Odisha mein koi challan hai kya"
- "Check e-challan for my vehicle OD02..."

## What you need

Vehicle number, or challan number with the registration or licence number the form asks for.

## Steps

1. Open https://echallan.parivahan.gov.in in the OpenClaw browser. For Odisha transport news and links see https://odishatransport.gov.in.
2. Choose the search by vehicle number or challan number and enter the value. If a captcha or OTP appears, ask the user to type it themselves.
3. Read each challan: number, date, place, offence, amount and status (pending or paid).
4. If the user wants to pay, give the portal link and explain the payment steps. Never enter a payment PIN or UPI PIN. Paying needs the approval step below.
5. If no challan is found, say so and say that a new challan can take time to appear.
6. If the page is down, times out or looks different from this description, tell the user, give the link and ask them to try later; do not guess values.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep names, ID numbers or application details after the answer unless the user asks for a reminder.

## Reply

Reply in the user's language (Odia, Hindi or English), short.
Say how many pending challans and the total shown, then each line. Do not give legal advice about disputing a challan; point to the transport office.

## Sources

https://echallan.parivahan.gov.in
https://odishatransport.gov.in
