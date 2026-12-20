---
name: in-rectification-154
description: Guide a rectification request under section 154 on the income tax portal for processing errors in an intimation (154, 143(1), rectification, CPC)
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🛠️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "income-tax",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["salaried"],
        "evidence": "https://www.freepressjournal.in/business/income-tax-refunds-still-stuck-for-many-here-is-why-notices-are-coming-what-you-should-do",
        "checked": "2026-12-19",
      },
  }
---

# File a rectification request (section 154)

## When to use

- "Intimation me galti hai, correct kaise karaun?"
- "My 143(1) intimation does not match my return, how do I fix it?"
- "Rectification request kaise file karte hain?"

## What you need

The intimation under section 143(1) (PDF or text) and a copy of the filed return or its acknowledgment.
The user's own login on the portal. Ask for these if missing.

## Steps

1. Read the intimation and the filed return. List each line where they differ (income, deductions, TDS credit, tax paid). A 143(1) intimation is not a penalty notice; say this first if the user is worried.
2. Tell the user whether the gap looks like a processing error (the department did not apply what was in the return). If the gap is because the return itself was wrong, say that a revised return may be the route and offer `in-revised-return`.
3. Ask the user to open https://www.incometax.gov.in/ and sign in. The user logs in to the portal themselves in the OpenClaw browser. Do not read or keep their password. Ask them to type any OTP or captcha.
4. Go to e-File > Rectification. Pick the assessment year and the intimation, then the option that matches the error. Fill only fields the user confirmed.
5. Show the user a summary of the request and wait for yes (see Approval). Then submit and read out the acknowledgment or transaction ID.
6. If the portal is down or shows a maintenance message, say so, and ask the user to try again later. If a page looks different from these steps, describe what you see and point to the linked official page instead of guessing. Never promise an outcome or a timeline; point to the official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the intimation or return beyond this chat.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: what differs and whether rectification fits. Then the numbered next action. Do not give tax advice; for disputes point to a chartered accountant.

## Sources

https://www.incometax.gov.in/
