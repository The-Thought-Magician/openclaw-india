---
name: in-refund-failed
description: Handle a failed income tax refund and request a re-issue on the portal after fixing the bank account (refund fail, reissue, refund return, CPC)
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🔁", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "income-tax",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "salaried"],
        "evidence": "https://www.businesstoday.in/amp/personal-finance/tax/story/why-your-income-tax-refund-isnt-credited-even-after-5-months-what-you-can-do-about-it-510571-2026-01-12",
        "checked": "2026-12-19",
      },
  }
---

# Re-issue a failed refund

## When to use

- "Refund fail ho gaya"
- "My income tax refund failed, how do I get it again?"
- "Refund reissue request kaise karein?"

## What you need

The user's own login on the portal, the assessment year, and the working bank account they want the refund in.
If they have an intimation or email about the failure, ask them to send it.

## Steps

1. Read any failure notice the user sent and note the reason (for example closed account, name mismatch, wrong IFSC).
2. Ask the user to open https://www.incometax.gov.in/ and sign in. The user logs in to the portal themselves in the OpenClaw browser. Do not read or keep their password. The user types any OTP or captcha.
3. First fix the cause. If the bank account was the problem, use `in-refund-bank-fix` so the correct account is validated and nominated.
4. Find the refund reissue request on the portal (see the official page for where it sits now). Choose the assessment year and the validated account.
5. Show the request and wait for yes (see Approval). Then submit and read out the acknowledgment.
6. If the portal is down or shows a maintenance message, say so, and ask the user to try again later. If a page looks different from these steps, describe what you see and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the failure notice beyond this chat.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: why the refund failed and whether a re-issue request is needed. Then the next action.

## Sources

https://www.incometax.gov.in/
https://www.businesstoday.in/amp/personal-finance/tax/story/why-your-income-tax-refund-isnt-credited-even-after-5-months-what-you-can-do-about-it-510571-2026-01-12
