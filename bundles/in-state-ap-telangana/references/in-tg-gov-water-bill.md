---
name: in-tg-gov-water-bill
description: Check a Hyderabad water bill by CAN and find the tanker booking route (HMWSSB, water bill pay, tanker book, Hyderabad Water)
homepage: https://www.hyderabadwater.gov.in
metadata:
  {
    "openclaw": { "emoji": "💧", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en", "ur"],
        "users": ["urban residents", "families"],
        "evidence": "https://www.hyderabadwater.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# HMWSSB water bill and tanker

## When to use

- "Water bill pay"
- "tanker book cheyyi"
- "Mera Hyderabad water bill kitna hai?"

## What you need

The CAN (consumer account number) from a bill, or a photo of the bill.
For a tanker, the address.

## Steps

1. Open https://www.hyderabadwater.gov.in and find the bill option. There is no API.
2. Enter the CAN as the user gives it. Read the owner name, amount due and due date.
3. For a tanker, open the tanker booking option on the same site and fill the address and quantity the user gives; show the form first (see Approval).
4. To pay, stop at the payment page and let the user pay themselves.
5. If the user sends a bill, read it and explain each line.
6. If the page is down, times out or no longer matches these steps, say so, do not guess a result, and give the official link to try again later. If a captcha or OTP appears, ask the user to type it or send it in chat for this one use.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the CAN or address after the task.

## Reply

Reply in the user's language, short, with the key fact first, then the next action.
Amount due and due date first, then the next action.

## Sources

https://www.hyderabadwater.gov.in
