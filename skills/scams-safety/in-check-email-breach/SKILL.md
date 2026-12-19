---
name: in-check-email-breach
description: Check if your email appeared in a public data breach and what to change (email leak, data breach, password leaked, XposedOrNot)
homepage: https://xposedornot.com/api_doc
metadata:
  {
    "openclaw": {
      "emoji": "🔓"
    },
    "india": {
      "area": "scams-safety",
      "access": "public_page",
      "languages": [
        "en",
        "hi"
      ],
      "users": [
        "salaried",
        "students"
      ],
      "evidence": "https://ianslive.in/indians-lose-over-rs-52976-crore-to-cyber-frauds-over-six-years-report--20260103154943",
      "checked": "2026-12-19"
    }
  }
---

# Check if my email was in a data breach

## When to use

- "Mera email leak hua kya"
- "Check data breach"
- "Kya mera password kisi breach mein aaya hai?"

## What you need

The email address to check, and the user's yes to sending it to a third-party breach service. Explain that the address leaves the chat. If the user says no, stop.

## Steps

1. Get the user's yes first. Say which service you will use: XposedOrNot, which has a free API described at https://xposedornot.com/api_doc.
2. Open that page with web_fetch and read the current endpoint and response format for an email check. Do not guess the endpoint.
3. Call it for the one address the user gave. Never look up an address the user does not own.
4. Read the result: which breaches, when, and which data types leaked (password, phone, address).
5. Haveibeenpwned needs a paid key (https://haveibeenpwned.com/API/v3); offer it only if the user already has a key.
6. If the service is down or the format changed, say so and do not guess; suggest the user try the XposedOrNot site by hand.
7. Advise: change the password on the affected site and anywhere it was reused, turn on two-step login, and be careful with SMS or calls that quote the leaked data.

## Privacy

Do not keep the email address or the breach result after the answer.

## Reply

Reply in the user's language. First line: found in N breaches, or not found. Then the breach names, the leaked data types and the dates. End with the three steps to take.

## Sources

https://xposedornot.com/api_doc
https://haveibeenpwned.com/API/v3
