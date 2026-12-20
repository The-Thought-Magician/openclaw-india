---
name: in-complaint-1912
description: Prepare and track a UP power supply, meter or billing complaint on UPPCL or by helpline 1912 (bijli nahi aa rahi, 1912, complaint status).
homepage: https://www.uppclonline.com/
metadata:
  {
    "openclaw": { "emoji": "🔌", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["elders", "households", "rural", "shopkeepers"],
        "evidence": "https://www.millenniumpost.in/nation/helpline-1912-becomes-a-support-system-for-electricity-consumers-around-99-complaints-resolved-in-2025-26-655830",
        "checked": "2026-12-19",
      },
  }
---

# Register power complaint

## When to use

- "bijli nahi aa rahi"
- "1912 complaint status"
- "Meter kharab hai, complaint kaise darj karein?"

## What you need

Consumer number (from the bill), the problem type (no supply, low voltage, meter fault, wrong bill), the address, and when it started. Any earlier complaint number.

## Steps

1. Ask the user to find the consumer number on a bill or SMS. If they have none, say the helpline 1912 can help look it up.
2. Open https://www.uppclonline.com/ in the OpenClaw browser. If it does not load, try https://consumer.uppcl.org/wss/pay_bill_home. If neither works, tell the user to call 1912 and prepare the details below.
3. Find the complaint or grievance option. Ask the user to log in with the number and type the OTP themselves.
4. Fill a draft: complaint type, consumer number, address, short description, start time. Stop at review and show it; submit only after the Approval step.
5. Give the user the complaint number shown. To track later, enter it on the same page or give it to 1912.
6. If supply is a danger (sparking wire, fallen line), tell the user to stay away and call 1912 or 112.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or the user's login details, in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or the answer), then the next action.

## Sources

https://www.uppclonline.com/
https://consumer.uppcl.org/wss/pay_bill_home
https://www.millenniumpost.in/nation/helpline-1912-becomes-a-support-system-for-electricity-consumers-around-99-complaints-resolved-in-2025-26-655830
