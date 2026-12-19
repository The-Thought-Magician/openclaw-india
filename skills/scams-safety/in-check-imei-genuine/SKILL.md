---
name: in-check-imei-genuine
description: Check a used phone's IMEI on Sanchar Saathi Know Your Mobile before buying (IMEI check, stolen phone, blacklisted, OLX second hand)
homepage: https://ceir.sancharsaathi.gov.in/Device/SancharSaathiKym.jsp
metadata:
  {
    "openclaw": {
      "emoji": "📱",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "scams-safety",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "olx-buyers",
        "students"
      ],
      "evidence": "https://ceir.sancharsaathi.gov.in/Device/SancharSaathiKym.jsp",
      "checked": "2026-12-19"
    }
  }
---

# Check a second-hand phone's IMEI

## When to use

- "Ye phone khareedna hai, IMEI check karo"
- "Is this used phone stolen?"
- "Purana phone lena hai, blacklist to nahi hai?"

## What you need

The 15 digit IMEI. Ask the seller to show it on the phone itself (dial *#06#) and compare it with the box or invoice. A dual-SIM phone has two IMEIs; check both.

## Steps

1. Ask the user for the IMEI shown on the phone's screen and on the box, and check that they match.
2. Open https://ceir.sancharsaathi.gov.in/Device/SancharSaathiKym.jsp in the OpenClaw browser (Know Your Mobile).
3. Enter the IMEI in the field. The page has a captcha: ask the user to type it. Do not try to bypass it.
4. Read the result: the make and model it shows, and whether the device is reported blacklisted or not. Compare the make and model with what the seller advertises.
5. The user can also send SMS KYM <IMEI> to 14422 from their own phone; mention it as an alternative.
6. If the result is blacklisted, the details do not match, or the IMEI will not show, tell the user not to buy.
7. If the page is down, has changed, or shows an error, stop, tell the user, and point them to the linked official page to finish by hand.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the IMEI after the answer unless the user asks.

## Reply

Reply in the user's language. First line: genuine and clear, blacklisted, or could not check. Then make and model match or not. End with the next action (buy or walk away).

## Sources

https://ceir.sancharsaathi.gov.in/Device/SancharSaathiKym.jsp
