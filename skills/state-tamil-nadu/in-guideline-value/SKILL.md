---
name: in-guideline-value
description: Look up the Tamil Nadu government guideline value for a street or survey number to plan registration cost (guideline value, stamp duty, TNREGINET).
homepage: https://tnreginet.gov.in/portal/
metadata:
  {
    "openclaw": { "emoji": "🏷️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-tamil-nadu",
        "access": "browser_login",
        "languages": ["ta", "en"],
        "users": ["buyers"],
        "evidence": "https://tnreginet.gov.in/portal/",
        "checked": "2026-12-19",
      },
  }
---

# Guideline value lookup

## When to use

- "Guideline value for my street"
- "என் தெருவின் வழிகாட்டி மதிப்பு என்ன"
- "Plot vaangaporen, guideline value evlo?"

## What you need

District, sub-registrar office or village, and the street name or survey number.

## Steps

1. Open https://tnreginet.gov.in/portal/ in the OpenClaw browser. If the page does not load, is down, or looks different from this description, tell the user, share the link, and ask them to check the official page later; do not guess its contents. Use the guideline value search for street or survey number.
2. Enter district, village or sub-registrar office, then street name or survey and sub-division number. If a captcha appears, ask the user to type it themselves. If an OTP is sent to the user's phone, ask the user to type it or send it in chat for this one use; never reuse it.
3. Read the value shown with its unit (for example per square foot or per hectare as the page states) and the land classification.
4. To estimate stamp duty, do arithmetic only with rates the user gives or the portal shows. Otherwise tell the user to check stamp duty and registration charges on the official page.
5. Say that the guideline value is not the market price and that the registration office is the final authority.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, captcha text or uploaded document contents after the task.

## Reply

Reply in Tamil or English as the user writes. First line: the guideline value with its unit and the place it applies to. Then the estimate if rates are known, and the next action.

## Sources

https://tnreginet.gov.in/portal/
