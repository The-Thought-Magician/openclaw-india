---
name: in-demand-check
description: Review an outstanding tax demand on the portal for interest or penalty errors and the rectification (154) option (tax demand, outstanding demand).
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": { "emoji": "⚖️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "income-tax",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["salaried", "shopkeepers"],
        "evidence": "https://www.freepressjournal.in/business/income-tax-refunds-still-stuck-for-many-here-is-why-notices-are-coming-what-you-should-do",
        "checked": "2026-12-19",
      },
  }
---

# Is my tax demand correct

## When to use

- "Mujhe 8000 ka demand dikha raha hai"
- "Check the outstanding demand on my income tax account"
- "Demand galat lag raha hai, kya karu?"

## What you need

The user at their own computer with the OpenClaw browser enabled, and the notice or intimation behind the demand if they have it (send it as a file). The user types the login, OTP and captcha.

## Steps

1. Open https://www.incometax.gov.in/ in the OpenClaw browser and ask the user to log in.
2. Find the outstanding demand page in the user's account and read each demand: assessment year, section, demand amount, interest, status.
3. Compare with the intimation under section 143(1) or the notice, and with 26AS and AIS. Look for a TDS credit that was not counted, a challan that was not matched, or interest that looks wrong.
4. If the demand looks right, tell the user how to pay (challan on the portal) but do not pay for them. If it looks wrong, explain the options on the portal: response to the demand, or a rectification request under section 154. Use the portal's own wording.
5. Do not submit a response or rectification yourself unless the user asks; show the exact text and fields first and follow the Approval section.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves, or send it in chat for this one use.
7. If the portal is down, shows a maintenance notice, or the page looks different from these steps, tell the user, do not retry in a loop, and point to the linked official help page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Do not keep the user's documents, income figures or login details after the task.

## Reply

Reply in the user's language. First line: the demand amount and whether it looks correct. Then why, and the next action and any date shown on the portal.

## Sources

https://www.incometax.gov.in/
https://www.freepressjournal.in/business/income-tax-refunds-still-stuck-for-many-here-is-why-notices-are-coming-what-you-should-do
