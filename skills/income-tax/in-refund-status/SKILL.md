---
name: in-refund-status
description: Check ITR processing and income tax refund status on the portal and explain the stage (refund status, ITR status, e-verified, processed, NSDL)
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": { "emoji": "💰", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "income-tax",
        "access": "browser_login",
        "languages": ["hi", "en", "ta", "te"],
        "users": ["elders", "salaried", "students"],
        "evidence": "https://www.businesstoday.in/amp/personal-finance/tax/story/why-your-income-tax-refund-isnt-credited-even-after-5-months-what-you-can-do-about-it-510571-2026-01-12",
        "checked": "2026-12-19",
      },
  }
---

# Check ITR and refund status

## When to use

- "Mera refund kab aayega?"
- "ITR refund status"
- "Mera ITR process hua ya nahi?"

## What you need

The user's own login on the portal, and the assessment year.
For the NSDL route: the PAN and assessment year.

## Steps

1. Ask the user to open https://www.incometax.gov.in/ and sign in. The user logs in to the portal themselves in the OpenClaw browser. Do not read or keep their password. The user types any OTP or captcha.
2. Open the filed return and read its status: e-verified or not, processed or not, refund determined, refund sent or failed. Use the labels the portal shows.
3. Option without login: the NSDL refund status page https://tin.tin.nsdl.com/oltas/refundstatuslogin.html takes PAN and assessment year. This link was not confirmed from every network, so if it does not open, use the portal route.
4. Explain the stage in one plain sentence. Not e-verified: the return is not valid until verified. Processed with refund: money goes to the nominated account. Failed: offer `in-refund-failed`. Stuck: offer `in-refund-delay-why`.
5. Do not guess a credit date. If the portal gives none, say so.
6. If the portal is down or shows a maintenance message, say so, and ask the user to try again later. If a page looks different from these steps, describe what you see and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the PAN beyond this chat.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, matching Hindi, Tamil or Telugu if they wrote in it.
First line: the current stage and refund amount if shown. Then the next action.

## Sources

https://www.incometax.gov.in/
https://tin.tin.nsdl.com/oltas/refundstatuslogin.html
https://www.businesstoday.in/amp/personal-finance/tax/story/why-your-income-tax-refund-isnt-credited-even-after-5-months-what-you-can-do-about-it-510571-2026-01-12
