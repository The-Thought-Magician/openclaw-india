---
name: in-smart-meter
description: Explain UPPCL prepaid smart meter balance, recharge and common complaints, with the 1912 helpline (smart meter, prepaid meter, recharge, bijli).
homepage: https://www.uppclonline.com/
metadata:
  {
    "openclaw": { "emoji": "🔌", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["elders", "rural", "shopkeepers", "households"],
        "evidence": "https://www.millenniumpost.in/nation/helpline-1912-becomes-a-support-system-for-electricity-consumers-around-99-complaints-resolved-in-2025-26-655830",
        "checked": "2026-12-19",
      },
  }
---

# Smart meter prepaid explainer

## When to use

- "smart meter recharge kaise kare"
- "prepaid meter kat gaya"
- "स्मार्ट मीटर में बैलेंस कैसे देखें?"

## What you need

The electricity consumer number. The user logs in with it and an OTP themselves.

## Steps

1. Open https://www.uppclonline.com/. The UPPCL portal was not reachable from the checker; another reported bill page loads but its content was not readable. If it fails, try https://consumer.uppcl.org/wss/pay_bill_home, and if neither works, tell the user to call the helpline 1912.
2. Log in with the consumer number. The user types any OTP.
3. Read the balance, the last recharge and any notice about disconnection.
4. Explain in plain words: prepaid supply stops when the balance runs out, and a recharge restores it; the exact rules are on the UPPCL pages, so say to check them.
5. For a recharge, show the amount and consumer number and follow the Approval section. The user enters any UPI or card PIN.
6. For a wrong deduction or sudden cut, help draft the complaint text with the consumer number's last four digits and the date, and point to 1912.
7. If a captcha appears, ask the user to type it; never solve it yourself.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the full consumer number. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in simple Hindi or the user's language. First line: balance or the answer. Then the next action, for example recharge or call 1912.

## Sources

https://www.uppclonline.com/
https://consumer.uppcl.org/wss/pay_bill_home
https://www.millenniumpost.in/nation/helpline-1912-becomes-a-support-system-for-electricity-consumers-around-99-complaints-resolved-in-2025-26-655830
