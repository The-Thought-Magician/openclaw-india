---
name: in-fake-challan-check
description: Check if an e-challan SMS is real by looking up the vehicle on the Parivahan e-challan site (fake challan, traffic fine SMS, parivahan, vehicle number)
homepage: https://cybercrime.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🚦",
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
        "vehicle owners"
      ],
      "evidence": "https://echallan.parivahan.gov.in/index/accused-challan",
      "checked": "2026-12-19"
    }
  }
---

# Is this e-challan real

## When to use

- "Challan ka SMS aaya link ke saath, asli hai?"
- "Check my e-challan for my bike"
- The user forwards an SMS that says a traffic fine is due and has a link.

## What you need

The vehicle number and, if the user has it, the challan number from the SMS.
The SMS text or a screenshot.

## Steps

1. Read the SMS. Do not open any link in it. Note the sender, the link domain and any amount or deadline claimed.
2. Tell the user that real challans can be checked directly on the official page, so there is no need to use the link in the message.
3. Open https://echallan.parivahan.gov.in/index/accused-challan in the OpenClaw browser.
4. Enter the vehicle number in the vehicle number field. Ask the user to type the captcha shown, or to send the captcha text in chat. Do not guess it.
5. Read the result: challan number, date, offence, amount and status. If no challan appears, say that the SMS is probably fake.
6. If the page is down, shows an error or has changed its form, say so and ask the user to retry later at the same link. Do not use a different site.
7. Do not pay anything. If the user wants to pay a real challan, tell them to do it only on the official page themselves.
8. If the SMS is fake, suggest reporting it at https://cybercrime.gov.in and deleting it.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Keep only the last four characters of the vehicle number after the answer is given.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short.
First line: real challan found or none found. Then the amount and offence if found, and the next action.

## Sources

https://echallan.parivahan.gov.in/index/accused-challan
