---
name: in-epf-passbook-voice
description: Read EPF balance and claim status aloud in the local language from the EPF passbook (PF balance, UAN, passbook, claim status)
homepage: https://passbook.epfindia.gov.in
metadata:
  {
    "openclaw": { "emoji": "🔊", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "language-access",
        "access": "browser_login",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["workers"],
        "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai",
        "checked": "2026-12-19",
      },
  }
---

# Read EPF balance aloud

## When to use

- "PF kitna jama hai"
- "What is my EPF balance and last contribution?"
- "என் பிஎஃப் இருப்பு எவ்வளவு?"

## What you need

The user's UAN login on https://passbook.epfindia.gov.in, signed in on their own machine. Ask for the UAN only if the user needs help; never ask for the password.

## Steps

1. Open https://passbook.epfindia.gov.in in the OpenClaw browser.
2. The user logs in: they type the UAN, password, captcha and any OTP themselves. Stop and wait.
3. Open the passbook for the member ID the user names. Read the latest balance, the last employer contribution month, and the employee and employer shares.
4. For claim status, read the status page the portal offers after login, only what it shows.
5. If login fails, the site is down or the page layout changed, say so and ask the user to check the portal later or read out the numbers on screen.
6. Do not click claim, withdrawal or transfer buttons. Reading only.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never keep the UAN password, OTP or captcha. Do not store the full UAN or balance in memory or files; show only the last four digits of the UAN if needed.

## Reply

Reply in the user's language (ask which one if unclear), short and plain. Put the key fact first, then the next action.
Balance and last contribution month first, then claim status, in the user's language.

## Sources

https://passbook.epfindia.gov.in
